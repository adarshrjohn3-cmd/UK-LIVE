"""Exercise the generated homepage in real headless Chromium at six device widths."""
import json
import os
import shutil
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
OUT=ROOT/"responsive-preview"
OUT.mkdir(exist_ok=True)
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass

server=ThreadingHTTPServer(("127.0.0.1",0),partial(QuietHandler,directory=str(SITE)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{server.server_port}/"
screens=[("phone-small",320,720),("phone",390,844),("tablet",768,1024),("laptop",1024,768),("laptop-wide",1366,768),("desktop",1920,1080)]
import re
for asset in SITE.rglob("*"):
    if asset.suffix in (".html",".xml",".json",".js") and asset.is_file():
        if re.search(r'//(?:[\w-]+\.)*(?:bbc\.com|bbc\.co\.uk|bbci\.co\.uk|bbc\.in)\b',asset.read_text(),re.I):
            raise AssertionError("Excluded BBC destination in "+str(asset))
print("Source check passed across pages, feeds and scripts")
results=[]
errors=[]
try:
    with sync_playwright() as p:
        chrome=shutil.which("google-chrome") or shutil.which("chromium")
        browser=p.chromium.launch(executable_path=chrome or None,args=["--no-sandbox"])
        for name,w,h in screens:
            page=browser.new_page(viewport={"width":w,"height":h},device_scale_factor=1,is_mobile=w<700,has_touch=w<900)
            # No external trackers, paid services or third-party requests.
            page.route("**/*",lambda route:route.continue_() if route.request.url.startswith(base) else route.abort())
            page.goto(base,wait_until="domcontentloaded")
            page.wait_for_selector("#fresh-carousel .latest-carousel__slide",timeout=20000)
            page.evaluate("document.fonts.ready")
            brand=page.evaluate("""() => ({
                link:document.querySelectorAll('link[data-uklb-brand]').length,
                header:getComputedStyle(document.querySelector('.site-header')).backgroundColor,
                paper:getComputedStyle(document.body).backgroundColor,
                card:getComputedStyle(document.querySelector('#fresh-carousel .latest-carousel__body')).backgroundColor,
                photo:getComputedStyle(document.querySelector('#fresh-carousel .latest-carousel__media')).position
            })""")
            if brand != {"link":1,"header":"rgb(19, 34, 56)","paper":"rgb(247, 245, 239)","card":"rgb(255, 253, 248)","photo":"relative"}:
                errors.append(f"{name}: brand theme not applied correctly {brand}")
            data=page.evaluate("""() => {
                const rect = id => { const r=document.querySelector(id).getBoundingClientRect();return {x:r.x,y:r.y,right:r.right,bottom:r.bottom,width:r.width,height:r.height}; };
                const slide=document.querySelector('.latest-carousel__slide');
                return {width:innerWidth,documentWidth:document.documentElement.scrollWidth,
                    lead:rect('#fresh-carousel'),slider:rect('#latest-carousel'),headlines:rect('#headlines'),
                    firstSlide:rect('.latest-carousel__slide'),photo:rect('.latest-carousel__image'),
                    grid: getComputedStyle(document.querySelector('.lead-layout')).gridTemplateColumns,
                    href:slide.getAttribute('href'),title:document.querySelector('#lead-title').innerText,
                    overflow:Array.from(document.querySelectorAll('body *')).filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.left < -2||r.right>innerWidth+2)&&getComputedStyle(e).position!=='absolute'&&!e.closest('.latest-carousel__track,.edition-quick-nav__inner,.news-alert-bar__stories,.filterbar__tabs,.world-clock-strip__inner,.primary-nav__inner');}).slice(0,12).map(e=>e.tagName+'.'+e.className)};
            }""")
            page.screenshot(path=str(OUT/(name+".png")),full_page=False)
            result={"device":name,"viewport":[w,h],**data}
            results.append(result)
            if data["documentWidth"]>w+2:errors.append(f"{name}: page horizontal overflow {data['documentWidth']} > {w}: {data['overflow']}")
            if not str(data["href"]).startswith("stories/"):errors.append(f"{name}: carousel does not link internally")
            if w>=700 and not (data["slider"]["x"]>=data["lead"]["right"]-2 and abs(data["slider"]["y"]-data["lead"]["y"])<3):errors.append(f"{name}: slider not beside lead")
            if w<700 and not (data["slider"]["y"]>=data["lead"]["bottom"]-2 and data["headlines"]["y"]>=data["slider"]["bottom"]-2):errors.append(f"{name}: phone reading order incorrect")
            if data["slider"]["width"]<200 or data["firstSlide"]["height"]<230:errors.append(f"{name}: news panel too small")
            fresh=page.locator("#fresh-carousel .latest-carousel__slide")
            trends=page.locator("#latest-carousel .latest-carousel__slide")
            links=page.locator("#lead-title a,#front-pair .latest-carousel__slide,#top-headlines h3 a").evaluate_all("nodes=>nodes.map(a=>a.getAttribute('href'))")
            if len(set(links))!=len(links) or not page.locator("#lead-story").is_visible():
                errors.append(f"{name}: duplicate report or missing main story")
            expected_paths=json.loads((SITE/"data/news.json").read_text())["trending_reports"]
            if trends.evaluate_all("cards=>cards.map(c=>c.getAttribute('href'))")!=expected_paths:
                errors.append(f"{name}: Trending carousel missing published reports")
            if not trends.count():errors.append(f"{name}: missing news panel")
            for link in page.locator("#front-pair .latest-carousel__slide").evaluate_all("nodes=>nodes.map(a=>a.getAttribute('href'))"):
                if not link.startswith("stories/") or not (SITE/link).is_file():errors.append(f"{name}: missing story {link}")
            for listing in ["index.html","categories/trending.html"]:
                html=(SITE/listing).read_text()
                if "Google approximate search volume" in html or 'class="trending-terms' in html or 'class="report-tile"' not in html:
                    errors.append(f"{name}: expected news cards in {listing}")
            if name=="desktop" and fresh.count()>1:
                before=page.locator("#fresh-carousel-counter").inner_text()
                page.mouse.move(0,0)
                page.wait_for_timeout(3450)
                after=page.locator("#fresh-carousel-counter").inner_text()
                result["autoplay_3_seconds"]=(before!=after)
                if before==after:errors.append("desktop: carousel did not advance after 3 seconds")
            if name=="desktop" and trends.count()>1:
                page.locator("#latest-carousel-pause").click()
                old=page.locator("#latest-carousel-counter").inner_text()
                page.locator("#latest-carousel-next").click()
                page.wait_for_timeout(650)
                if old==page.locator("#latest-carousel-counter").inner_text():errors.append("Trending controls failed")
            print("DUAL CAROUSELS",name,fresh.count(),trends.count())
            print("RESPONSIVE",name,w,h,"document",data["documentWidth"],"slider",round(data["slider"]["width"]),"lead",data["title"][:90])
            page.locator("#area-switch select").select_option("/local/edinburgh.html")
            page.wait_for_url("**/local/edinburgh.html")
            page.wait_for_selector(".place-mast h1")
            if "Edinburgh" not in page.locator(".place-mast h1").inner_text() or page.evaluate("document.documentElement.scrollWidth")>w+2:
                errors.append(f"{name}: local edition navigation or width failed")
            if any(not s.startswith("Edinburgh ·") for s in page.locator(".place-item small").all_text_contents()):
                errors.append(f"{name}: unrelated local story")
            print("LOCAL CHECK",name,page.locator(".place-item").count())
            # The ILR article uses a single reading column and a final responsive comparison.
            page.goto(base+"stories/uk-ilr-28-day-deadline-five-more-years-2027.html",wait_until="domcontentloaded")
            page.wait_for_selector(".ilr-deadline-story .ilr-comparison",timeout=10000)
            article=page.evaluate("""() => {
                const rect = s => {const r=document.querySelector(s).getBoundingClientRect();return {left:r.left,right:r.right,top:r.top,bottom:r.bottom,width:r.width};};
                const story=document.querySelector('.ilr-deadline-story');
                const body=document.querySelector('.ilr-deadline-story .article-body');
                const comparison=document.querySelector('.ilr-comparison');
                return {viewport:document.documentElement.clientWidth,documentWidth:document.documentElement.scrollWidth,
                    story:rect('.ilr-deadline-story'),header:rect('.ilr-deadline-story .article-header'),
                    body:rect('.ilr-deadline-story .article-body'),comparison:rect('.ilr-comparison'),
                    table:rect('.ilr-table'),tableDisplay:getComputedStyle(document.querySelector('.ilr-table')).display,
                    finalSection:story.lastElementChild===comparison,
                    readingOrder:!!(body.compareDocumentPosition(comparison)&Node.DOCUMENT_POSITION_FOLLOWING)};
            }""")
            result["ilr_article"]=article
            if article["documentWidth"]>w+2:errors.append(f"{name}: ILR article horizontal overflow {article['documentWidth']} > {w}")
            if not article["finalSection"] or not article["readingOrder"]:errors.append(f"{name}: ILR comparison not at end")
            if article["comparison"]["top"]<article["body"]["bottom"]-2:errors.append(f"{name}: ILR comparison overlaps news")
            for key in ("story","header","body","comparison","table"):
                if article[key]["left"] < -2 or article[key]["right"]>w+2:errors.append(f"{name}: ILR {key} outside viewport")
            if w<700:
                if abs(article["header"]["left"]-article["body"]["left"])>2 or abs(article["header"]["width"]-article["body"]["width"])>2:errors.append(f"{name}: ILR headline/body widths not aligned")
                if article["tableDisplay"]!="block":errors.append(f"{name}: ILR mobile comparison not stacked")
            page.screenshot(path=str(OUT/(name+"-ilr-top.png")),full_page=False)
            page.locator(".ilr-comparison").scroll_into_view_if_needed()
            page.screenshot(path=str(OUT/(name+"-ilr-comparison.png")),full_page=False)
            print("ILR RESPONSIVE",name,w,h,"document",article["documentWidth"],"comparison",article["tableDisplay"])
            # The portraits must not use a centre crop that cuts off the subjects' heads.
            film_paths = [
                "stories/avengers-doomsday-jumanji-christmas-box-office-december-2026.html",
                "stories/shah-rukh-khan-king-350-crore-box-office-december-2026.html",
                "stories/narnia-starfighter-2027-film-release-guide-december-2026.html",
            ]
            page.goto(base+"categories/entertainment.html",wait_until="domcontentloaded")
            film_cards=page.locator("#film-entertainment-29-dec .newspaper-desks__card img")
            crop=film_cards.evaluate_all("""nodes=>nodes.map(i=>{
                const r=i.getBoundingClientRect(),s=getComputedStyle(i);
                return {width:r.width,height:r.height,position:s.objectPosition,fit:s.objectFit,
                    within:r.left>=-2&&r.right<=innerWidth+2};
            })""")
            if len(crop)!=3 or any(not c["within"] or c["height"]<=0 or abs(c["width"]/c["height"]-4/3)>.025 or c["position"]!="50% 0%" or c["fit"]!="cover" for c in crop):
                errors.append(f"{name}: film desk face-safe frames failed: {crop}")
            result["film_card_frames"]=crop
            for path in film_paths:
                page.goto(base+path,wait_until="domcontentloaded")
                figure=page.locator("#main .article-figure img").first
                framed=figure.evaluate("""i=>{const r=i.getBoundingClientRect(),f=i.closest('figure').getBoundingClientRect(),s=getComputedStyle(i);return {
                    width:r.width,height:r.height,position:s.objectPosition,fit:s.objectFit,
                    centered:Math.abs((r.left+r.right)-(f.left+f.right))<4,
                    within:r.left>=-2&&r.right<=innerWidth+2};}""")
                if not framed["centered"] or not framed["within"] or framed["height"]<=0 or abs(framed["width"]/framed["height"]-4/3)>.025 or framed["position"]!="50% 0%" or framed["fit"]!="cover":
                    errors.append(f"{name}: film article frame failed: {path} {framed}")
            print("FILM PORTRAIT FRAMING",name,crop)
            # Sample each article category plus every original special report at every width.
            # At phone width also validate every generated story, with local assets only.
            feed=json.loads((SITE/"data/news.json").read_text(encoding="utf-8"))
            groups={}
            originals=[]
            for item in feed.get("items",[]):
                story_path=item.get("article_path","")
                if not story_path.startswith("stories/") or not (SITE/story_path).is_file():continue
                groups.setdefault(item.get("category",""),[]).append(story_path)
                if item.get("source")=="UK Live Brief":originals.append(story_path)
            sample=sorted(set(originals+[p for paths in groups.values() for p in paths[:2]]))
            if name=="phone":
                sample=sorted(set(sample+[str(p.relative_to(SITE)) for p in (SITE/"stories").glob("*.html")]))
            failures=[]
            for story_path in sample:
                page.goto(base+story_path,wait_until="domcontentloaded",timeout=15000)
                check=page.evaluate("""() => {
                    const nodes=[...document.querySelectorAll('#main .article-header,#main .article-figure,#main .article-body,#main .ilr-report__body')];
                    const viewport=document.documentElement.clientWidth;
                    return {viewport,width:document.documentElement.scrollWidth,heading:!!document.querySelector('#main h1'),brand:document.querySelectorAll('link[data-uklb-brand]').length===1&&getComputedStyle(document.body).backgroundColor==='rgb(247, 245, 239)',overflow:nodes.filter(n=>{const r=n.getBoundingClientRect();return r.left< -2||r.right>viewport+2}).map(n=>n.className)};
                }""")
                if check["width"]>w+2 or check["overflow"] or not check["heading"] or not check["brand"]:
                    failures.append((story_path,check))
            result["article_pages_checked"]=len(sample)
            result["article_failures"]=failures
            if failures:errors.append(f"{name}: {len(failures)} article layout failures: {failures[:5]}")
            print("ALL NEWS RESPONSIVE",name,"checked",len(sample),"failed",len(failures))
            page.close()
        browser.close()
finally:
    server.shutdown()
    (OUT/"results.json").write_text(json.dumps({"results":results,"errors":errors},indent=2),encoding="utf-8")
if errors:
    raise AssertionError("; ".join(errors))
print("RESPONSIVE CHECK PASSED:",len(results),"viewport sizes")
