"""Original film desk reporting and a clearly dated 2027 release guide."""
import json
from html import escape
from pathlib import Path
try:
    from . import feature_news_20261229 as morning
except ImportError:
    import feature_news_20261229 as morning

SITE=Path(__file__).resolve().parents[1]/"site"
FDA="https://filmdistributorsassociation.com/release-schedule/past-present-and-future-releases/"
AP="https://apnews.com/article/avengers-doomsday-box-office-7b9788518b04a9642e8fc959bfa364e9"
SCREEN="https://d1nslcd7m2225b.cloudfront.net/news/avengers-doomsday-hits-1-5bn-worldwide-on-second-weekend-jumanji-open-world-debuts-on-114m/5223681.article"
SONY="https://www.sonypictures.com/movies/jumanjiopenworld"
KING="https://www.sacnilk.com/quicknews/King_2026_Box_Office_Collection_Day_6"
KING_IT="https://www.indiatoday.in/amp/movies/bollywood/story/king-box-office-collection-day-5-rs-352-crore-worldwide-domestic-collections-dip-3070525-2026-12-29"
NARNIA="https://www.netflix.com/tudum/articles/narnia-release-date"
STAR="https://www.starwars.com/films/star-wars-starfighter"
STORIES=[
{
"slug":"avengers-doomsday-jumanji-christmas-box-office-december-2026",
"title":"Avengers: Doomsday passes $1.5 billion as Jumanji challenges Marvel at Christmas",
"abstract":"Marvel's latest Avengers film reached around $1.5 billion worldwide after its second weekend. Jumanji: Open World made an estimated $114 million globally on its opening weekend, while UK cinemas continue to show the major Christmas releases.",
"category":"Entertainment","region":"Film and UK cinemas","stamp":"2026-12-29T07:52:03Z",
"url":AP,
"photo":"Robert_Downey_Jr_2014_Comic_Con.jpg",
"caption":"Robert Downey Jr at San Diego Comic-Con in July 2014, promoting an earlier Avengers film. Archive portrait, not a still or photograph from Avengers: Doomsday.",
"sections":[
("Marvel remains the biggest draw","The Christmas holiday brought two of Hollywood's biggest franchises into direct competition. Studio estimates reported by the Associated Press and Screen International for 25–27 December put Avengers: Doomsday at about $118 million in North America in its second weekend and $262.6 million across the world during that period. Its cumulative worldwide ticket revenue had reached approximately $1.5 billion. These are estimated ticket sales in US dollars, not studio profit."),
("A big start for Jumanji","Sony Pictures' Jumanji: Open World was the weekend's leading new release worldwide. The action-adventure grossed an estimated $56 million in the United States and Canada and another $58 million internationally, for about $114 million in total. Sony describes the film as the final chapter of its recent Jumanji trilogy, bringing back Dwayne Johnson, Jack Black, Kevin Hart and Karen Gillan. The UK release calendar lists it from 23 December, rated 12A."),
("What is happening in British cinemas?","The Film Distributors’ Association previously reported that Avengers: Doomsday opened to £44.11 million over five days in the UK and Ireland, including previews. That figure is for the opening period reported on 21 December, not the subsequent Christmas weekend. British readers should not confuse the worldwide or North American estimates with the latest UK-only total; the next UK and Ireland chart may revise the local picture."),
("Other choices over the holidays","Dune: Part Three remained a significant competitor, with Screen International reporting around $90 million worldwide over the Christmas weekend. Families also have The Angry Birds Movie 3, which the UK release calendar lists from Boxing Day with a PG certificate. Check local cinema listings for available shows and accessibility arrangements."),
("Why the distinction matters","The headline figures measure cinema ticket revenue and may change when final distributor returns are available. They do not show production and marketing expenses or how revenue is split between cinemas and distributors. UK Live Brief will distinguish opening weekend, cumulative total and individual territories when reporting box-office figures.")
],
"sources":[("Associated Press: studio estimates for the 25–27 December weekend",AP),("Screen International: worldwide box-office estimates, 28 December",SCREEN),("Film Distributors’ Association: UK and Ireland opening weekend figures, 21 December","https://filmdistributorsassociation.com/2026/12/dunesday-delivers-record-breaking-box-office-results-to-uk-ireland-cinemas/"),("UK film release schedule",FDA),("Sony Pictures: official Jumanji: Open World film information",SONY)],
"note":"Original UK Live Brief analysis of dated trade and studio estimates. Figures are rounded and provisional; no proprietary film posters, stills, music or trailer footage are reproduced."
},
{
"slug":"shah-rukh-khan-king-350-crore-box-office-december-2026",
"title":"Shah Rukh Khan's King passes ₹350 crore worldwide, but Monday brings a sharp slowdown",
"abstract":"Trade estimates published on 29 December put the action thriller above ₹350 crore globally after five days. Box-office reports differ on the precise total, and its first Monday in Indian cinemas was markedly quieter.",
"category":"Entertainment","region":"Indian cinema and UK releases","stamp":"2026-12-29T07:52:02Z",
"url":KING,
"photo":"Shah_Rukh_Khan_at_Jab_Harry_Met_Sejal_new_song_launch_'Beech_Beech_Mein'.jpg",
"caption":"Shah Rukh Khan at a song-launch event for Jab Harry Met Sejal in July 2017. Archive portrait, not a still or photograph from King.",
"sections":[
("A milestone after five days","The latest Shah Rukh Khan action film, King, passed the ₹350 crore mark in worldwide cinema takings by the end of its first Monday, according to Indian industry reporting on 29 December. One crore is ten million rupees, making ₹350 crore equivalent to ₹3.5 billion. Both Sacnilk and India Today placed the worldwide gross above that threshold, although their precise running estimates differed."),
("First weekday test","The strong holiday opening did not carry over at the same pace into Monday. Sacnilk's daily India chart estimated Monday net ticket receipts at ₹15.35 crore, down from ₹38 crore on Sunday. Bollywood Hungama reported a slightly different Monday figure of ₹14.80 crore. Industry trackers collect and update figures using different reporting methods; the numbers should be treated as estimates rather than audited receipts. A post-holiday drop does not by itself establish the overall commercial outcome."),
("What is the film?","King is an action thriller directed by Siddharth Anand, starring Shah Rukh Khan. The Film Distributors’ Association lists Yash Raj Films as the UK distributor and confirms a UK theatrical release on 24 December. For viewers in Britain, the relevant showtimes and language or subtitle options depend on the venue. Check local listings rather than relying on a worldwide box-office total to infer how many UK screens are showing it."),
("Gross, net and profit are different","The worldwide gross is the total estimated value of ticket receipts across reporting territories. Indian net is a separate measure, excluding applicable taxes from Indian ticket revenue. A film's gross is not the income kept by its producers, and it cannot be compared directly with India net figures or used alone to declare a profit."),
("What to watch next","Tuesday 29 December is the sixth day of the release. Early live estimates can move throughout the day, so this report uses the completed five-day milestone rather than treating partial Tuesday sales as a final number. The next meaningful comparison is how the film performs through its second weekend.")
],
"sources":[("Sacnilk: daily box-office tracking, 29 December",KING),("India Today: five-day worldwide milestone, 29 December",KING_IT),("Bollywood Hungama: first Monday India estimates, 29 December","https://www.bollywoodhungama.com/news/box-office-special-features/king-box-office-day-5-shah-rukh-khan-starrer-collects-rs-14-80-crores-on-first-monday-five-day-total-approaches-rs-178-crores/"),("Film Distributors’ Association: official UK release schedule",FDA)],
"note":"Original report using independently published, provisional trade estimates. The 350-crore threshold is supported by more than one source. The image is a licensed archive photograph, not promotional material for King."
},
{
"slug":"narnia-starfighter-2027-film-release-guide-december-2026",
"title":"Narnia returns in February and Star Wars in May: two major movies to watch in 2027",
"abstract":"A year-ahead film guide: Greta Gerwig's adaptation of The Magician's Nephew is scheduled for 12 February, with Ryan Gosling's Star Wars: Starfighter set for 28 May. Here is what the studios have confirmed so far.",
"category":"Entertainment","region":"Film release guide","stamp":"2026-12-29T07:52:01Z",
"url":NARNIA,
"photo":"Greta_Gerwig_at_the_2024_Cannes_Film_Festival.jpg",
"caption":"Director Greta Gerwig at the 2024 Cannes Film Festival. Archive photograph, not a scene from the forthcoming Narnia film.",
"sections":[
("Two dates for the 2027 cinema diary","As 2026 draws to a close, studios are already promoting major films for next year. UK Live Brief has selected two high-profile releases with official theatrical dates. This is a forward-looking guide compiled on 29 December, not a claim that either studio announced its film today. Release plans can change."),
("12 February: a new visit to Narnia","Netflix has announced a global theatrical release on 12 February 2027 for Narnia: The Magician's Nephew, written and directed by Greta Gerwig. Rather than retelling The Lion, the Witch and the Wardrobe, the film adapts the C. S. Lewis novel about how Narnia came into existence. Netflix has published an official trailer and film information, including newcomer leads David McKenna and Beatrice Campbell and cast members Emma Mackey, Daniel Craig and Meryl Streep."),
("28 May: Star Wars: Starfighter","Lucasfilm's official film page lists 28 May 2027 as the theatrical release date for Star Wars: Starfighter, directed by Shawn Levy. Ryan Gosling plays Kade Auberon, a new character, alongside a cast that includes Matt Smith, Mia Goth and Amy Adams. The project introduces an original story rather than a retelling of a previous Star Wars film. The studio has released a teaser trailer."),
("Cinema release is not the same as streaming","Netflix describes Narnia as a global cinema event, including IMAX. The date given above is its theatrical launch, not a promise that it will be available to stream on the same date. Starfighter is also a theatrical release; its eventual home-viewing arrangements should not be inferred from the cinema date. Ticket times, formats and availability in the UK will depend on final distributor and venue listings."),
("Watch the official trailers","Readers can view the trailers directly on Netflix's Tudum site and the official Star Wars website using the links below. We do not reproduce studio film clips or music. UK Live Brief will monitor release-date changes and subsequent announcements.")
],
"sources":[("Netflix Tudum: Narnia official trailer and release information, 15 December",NARNIA),("Lucasfilm: official Star Wars: Starfighter film page",STAR),("Lucasfilm teaser trailer announcement, 30 November","https://www.starwars.com/news/star-wars-starfighter-trailer"),("The Guardian's 29 December year-ahead movie guide","https://www.theguardian.com/film/2026/dec/29/30-films-to-look-forward-to-in-2027")],
"note":"Dated forward-looking editorial guide. Studio announcements predate this report; future release dates and UK showtimes remain subject to change."
}]

def publish(site=SITE):
    """Insert three original stories without replacing unrelated coverage."""
    feed=site/"data/news.json"
    data=json.loads(feed.read_text(encoding="utf-8"))
    rows=[morning.row_for(s,site) for s in STORIES]
    if site==SITE:
        try:
            from .feature_news_20261226 import cache_edition_photos
        except ImportError:
            from feature_news_20261226 import cache_edition_photos
        cache_edition_photos(rows)
    paths={r["article_path"] for r in rows}
    urls={r["url"].rstrip("/") for r in rows}
    for s,r in zip(STORIES,rows):
        dest=site/r["article_path"]
        dest.parent.mkdir(parents=True,exist_ok=True)
        html=morning.article(s,r).replace('categories/uk-news.html','categories/entertainment.html').replace('Official sources and verification','Sources and verification')
        dest.write_text(html,encoding="utf-8")
    data["items"]=sorted(rows,key=lambda r:r["published_at"],reverse=True)+[r for r in data.get("items",[]) if r.get("article_path") not in paths and str(r.get("url","")).rstrip("/") not in urls]
    feed.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    sm=site/"sitemap.xml"
    xml=sm.read_text(encoding="utf-8")
    for r in rows:
        u=morning.news.BASE+r["article_path"]
        if u not in xml:
            xml=xml.replace("</urlset>","<url><loc>"+escape(u)+"</loc></url>\n</urlset>",1)
    sm.write_text(xml,encoding="utf-8")
    for file,prefix,marker,ident in [
        ("index.html","","<section class=\"container newspaper-desks\" id=\"news-desks\"","film-desk-29-dec"),
        ("categories/entertainment.html","../","<section class=\"container category-results\"","film-entertainment-29-dec")
    ]:
        p=site/file
        if not p.exists():continue
        h=p.read_text(encoding="utf-8")
        if marker in h and 'id="'+ident+'"' not in h:
            p.write_text(h.replace(marker,morning.panel(rows,prefix,ident,"Film desk · 29 December")+"\n"+marker,1),encoding="utf-8")
    print("Published three original film desk reports.")

if __name__=="__main__":
    publish()

