"""Add direct newsroom profile links to every generated footer.
No widgets, trackers, cookies, or additional third-party scripts.
"""
from html import escape
from pathlib import Path
import re

SITE=Path(__file__).resolve().parents[1]/"site"
PROFILES=[
  [
    "Facebook",
    "https://www.facebook.com/profile.php?id=61597934823692"
  ],
  [
    "Instagram",
    "https://www.instagram.com/uklivebrief/"
  ],
  [
    "TikTok",
    "https://www.tiktok.com/@uklivebrief"
  ],
  [
    "Threads",
    "https://www.threads.com/@uklivebrief"
  ],
  [
    "X",
    "https://x.com/UKLiveBrief"
  ],
  [
    "Bluesky",
    "https://bsky.app/profile/uklivebrief.bsky.social"
  ],
  [
    "YouTube",
    "https://www.youtube.com/@uklivebrief"
  ],
  [
    "WhatsApp",
    "https://wa.me/447440611650"
  ]
]
STYLE="""<style id="uklb-social-style">
.uklb-social{border-top:1px solid rgba(255,255,255,.2);padding:16px 0;margin-top:12px;display:flex;align-items:center;flex-wrap:wrap;gap:10px 18px;color:inherit}
.uklb-social strong{font-size:.78rem;text-transform:uppercase;letter-spacing:.06em}
.uklb-social a{font-size:.85rem;color:inherit;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:4px 0}
.uklb-social a:focus-visible{outline:2px solid currentColor;outline-offset:3px}
</style>"""
def publish(site=SITE):
    links=''.join('<a href="'+escape(url,quote=True)+'" target="_blank" rel="me noopener noreferrer">'+escape(label)+'</a>' for label,url in PROFILES)
    markup='<nav class="uklb-social" aria-label="UK Live Brief social media" id="uklb-social-links"><strong>Follow UK Live Brief</strong>'+links+"</nav>"
    count=0
    for path in site.rglob("*.html"):
        content=path.read_text(encoding="utf-8")
        if '<footer class="footer"' not in content:
            continue
        # Rebuild idempotently so profile corrections propagate throughout site.
        content=re.sub(r'<nav\b[^>]*\bid="uklb-social-links"[^>]*>.*?</nav>',"",content,flags=re.S)
        content=re.sub(r'<style\b[^>]*\bid="uklb-social-style"[^>]*>.*?</style>',"",content,flags=re.S)
        if "</head>" not in content:
            continue
        content=content.replace("</head>",STYLE+"</head>",1)
        if '<div class="footer__bottom">' in content:
            content=content.replace('<div class="footer__bottom">',markup+'<div class="footer__bottom">',1)
        else:
            # Generated story/category templates have a shorter, single-container footer.
            content,changed=re.subn(r'(</div>\s*</footer>)',lambda m:markup+m.group(1),content,count=1)
            if not changed:
                content=content.replace('</footer>',markup+'</footer>',1)
        path.write_text(content,encoding="utf-8")
        count+=1
    if not count:
        raise RuntimeError("No site footers received newsroom social links")
    print("Added social profile links to",count,"pages.")

if __name__=="__main__":
    publish()
