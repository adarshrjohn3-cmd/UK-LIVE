"""Exercise the generated homepage in real headless Chromium at four device widths."""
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
            page.wait_for_selector(".latest-carousel__slide",timeout=20000)
            page.evaluate("document.fonts.ready")
            data=page.evaluate("""() => {
                const rect = id => { const r=document.querySelector(id).getBoundingClientRect();return {x:r.x,y:r.y,right:r.right,bottom:r.bottom,width:r.width,height:r.height}; };
                const slide=document.querySelector('.latest-carousel__slide');
                return {width:innerWidth,documentWidth:document.documentElement.scrollWidth,
                    lead:rect('#lead-story'),slider:rect('#latest-carousel'),headlines:rect('#headlines'),
                    firstSlide:rect('.latest-carousel__slide'),photo:rect('.latest-carousel__image'),
                    grid: getComputedStyle(document.querySelector('.lead-layout')).gridTemplateColumns,
                    href:slide.getAttribute('href'),title:document.querySelector('#lead-title').innerText,
                    overflow:Array.from(document.querySelectorAll('body *')).filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.left < -2||r.right>innerWidth+2)&&getComputedStyle(e).position!=='absolute'&&!e.closest('.latest-carousel__track,.edition-quick-nav__inner,.news-alert-bar__stories,.filterbar__tabs,.world-clock-strip__inner,.primary-nav__inner');}).slice(0,12).map(e=>e.tagName+'.'+e.className)};
            }""")
            page.screenshot(path=str(OUT/(name+".png")),full_page=False)
            result={"device":name,"viewport":[w,h],**data}
            results.append(result)
            if data["documentWidth"]>w+2:errors.append(f"{name}: page horizontal overflow {data['documentWidth']} > {w}: {data['overflow']}")
            if not str(data["href"]).startswith(("stories/","categories/trending.html")):errors.append(f"{name}: carousel does not link internally")
            if w>=900 and not (data["slider"]["x"]>=data["lead"]["right"]-2 and abs(data["slider"]["y"]-data["lead"]["y"])<3):errors.append(f"{name}: slider not beside lead")
            if 700<=w<900 and not (data["slider"]["y"]>=data["lead"]["bottom"]-2 and data["headlines"]["x"]>=data["slider"]["right"]-2):errors.append(f"{name}: tablet panel positions incorrect")
            if w<700 and not (data["slider"]["y"]>=data["lead"]["bottom"]-2 and data["headlines"]["y"]>=data["slider"]["bottom"]-2):errors.append(f"{name}: phone reading order incorrect")
            if data["slider"]["width"]<200 or data["firstSlide"]["height"]<230:errors.append(f"{name}: news panel too small")
            if name=="desktop":
                before=page.locator("#latest-carousel-counter").inner_text()
                page.mouse.move(0,0)
                page.wait_for_timeout(3450)
                after=page.locator("#latest-carousel-counter").inner_text()
                result["autoplay_3_seconds"]=(before!=after)
                if before==after:errors.append("desktop: carousel did not advance after 3 seconds")
            print("RESPONSIVE",name,w,h,"document",data["documentWidth"],"slider",round(data["slider"]["width"]),"lead",data["title"][:90])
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
            page.close()
        browser.close()
finally:
    server.shutdown()
    (OUT/"results.json").write_text(json.dumps({"results":results,"errors":errors},indent=2),encoding="utf-8")
if errors:
    raise AssertionError("; ".join(errors))
print("RESPONSIVE CHECK PASSED:",len(results),"viewport sizes")
