"""Publish UKLB profile links and opt-in article video players after all story generators.
Video IDs must be verified against the official UKLB channel before adding to the manifest.
No YouTube request is made until a reader actively clicks Play. No third-party widgets.
"""
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
MANIFEST = ROOT / 'config' / 'social_video_links.json'
PROFILES = [
    ('Facebook', 'https://www.facebook.com/profile.php?id=61597934823692'),
    ('Instagram', 'https://www.instagram.com/uklivebrief/'),
    ('TikTok', 'https://www.tiktok.com/@uklivebrief'),
    ('YouTube', 'https://www.youtube.com/@uklivebrief'),
    ('LinkedIn', 'https://www.linkedin.com/company/147145778/'),
    ('Threads', 'https://www.threads.com/@uklivebrief'),
    ('Bluesky', 'https://bsky.app/profile/uklivebrief.bsky.social'),
    ('X', 'https://x.com/UKLiveBrief'),
    ('WhatsApp', 'https://wa.me/447440611650'),
]
PLATFORM_HOSTS = {
    'Facebook': {'facebook.com','www.facebook.com','fb.watch'},
    'Instagram': {'instagram.com','www.instagram.com'},
    'TikTok': {'tiktok.com','www.tiktok.com','vm.tiktok.com'},
    'LinkedIn': {'linkedin.com','www.linkedin.com'},
    'Threads': {'threads.com','www.threads.com','threads.net','www.threads.net'},
    'Bluesky': {'bsky.app'}, 'X': {'x.com','www.x.com'},
}
STYLE = '''<style id="uklb-social-style">
.uklb-social{border-top:1px solid rgba(255,255,255,.2);padding:16px 0;margin-top:12px;display:flex;align-items:center;flex-wrap:wrap;gap:10px 18px;color:inherit}
.uklb-social strong{font-size:.78rem;text-transform:uppercase;letter-spacing:.06em}
.uklb-social a{font-size:.85rem;color:inherit;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:4px 0}
.uklb-social a:focus-visible{outline:2px solid currentColor;outline-offset:3px}
.uklb-watch{display:block;clear:both;width:100%;max-width:100%;margin:16px auto;box-sizing:border-box;grid-column:1/-1}
.uklb-player{position:relative;display:block;margin:0 auto;width:100%;max-width:420px;aspect-ratio:16/9;background:#111;overflow:hidden}
.uklb-player iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.uklb-play{position:absolute;inset:0;width:100%;height:100%;border:0;background:#111;color:#fff;cursor:pointer;display:grid;place-items:center}
.uklb-play-icon{display:grid;place-items:center;background:#ff0033;color:#fff;border-radius:12px;width:68px;height:46px;font-size:25px}
.uklb-play:focus-visible{outline:3px solid #e3bc72;outline-offset:-4px}
</style>'''
SCRIPT = '''(() => { 'use strict'; document.addEventListener('click', (event) => {
  const button = event.target.closest('.uklb-play[data-youtube-id]');
  if (!button) return;
  const id = button.dataset.youtubeId;
  if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
  const iframe = document.createElement('iframe');
  iframe.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&playsinline=1&rel=0';
  iframe.title = 'UK Live Brief news video';
  iframe.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; web-share';
  iframe.allowFullscreen = true;
  iframe.referrerPolicy = 'strict-origin-when-cross-origin';
  button.replaceWith(iframe); iframe.focus();
}); })();\n'''

def href(url, label, css=''):
    cls = ' class="'+escape(css,quote=True)+'"' if css else ''
    return '<a'+cls+' href="'+escape(url,quote=True)+'" target="_blank" rel="noopener noreferrer">'+escape(label)+'</a>'

def safe_post_url(label, value):
    if not isinstance(value,str): return None
    parts = urlsplit(value)
    return value if parts.scheme == 'https' and parts.hostname in PLATFORM_HOSTS.get(label,set()) and not parts.username and not parts.password else None

def video_panel(record):
    video = record.get('youtube','') if isinstance(record,dict) else ''
    if not isinstance(video,str) or not re.fullmatch(r'[A-Za-z0-9_-]{11}',video):
        return ''
    return '<section id="uklb-watch-news" class="uklb-watch" aria-label="News video"><div class="uklb-player"><button class="uklb-play" type="button" data-youtube-id="'+escape(video,quote=True)+'" aria-label="Play YouTube video (connects to YouTube)" title="Play YouTube video (connects to YouTube)"><span class="uklb-play-icon" aria-hidden="true">▶</span></button></div></section>'

def publish(site=SITE, manifest=MANIFEST):
    videos = json.loads(manifest.read_text(encoding='utf-8')) if manifest.exists() else {}
    if not isinstance(videos,dict): raise ValueError('Video manifest must be an object')
    (site/'assets').mkdir(exist_ok=True,parents=True)
    (site/'assets'/'uklb-watch.js').write_text(SCRIPT,encoding='utf-8')
    links=''.join(href(url,label) for label,url in PROFILES)
    markup='<nav class="uklb-social" aria-label="UK Live Brief social media" id="uklb-social-links"><strong>Follow UK Live Brief</strong>'+links+'</nav>'
    count=stories=linked=0
    for path in site.rglob('*.html'):
        content=path.read_text(encoding='utf-8')
        if '<footer class="footer"' not in content or '</head>' not in content: continue
        # Only remove our own injected elements, then re-create. No article text is altered.
        content=re.sub(r'<nav\b[^>]*\bid="uklb-social-links"[^>]*>.*?</nav>','',content,flags=re.S)
        content=re.sub(r'<style\b[^>]*\bid="uklb-social-style"[^>]*>.*?</style>','',content,flags=re.S)
        content=re.sub(r'<section\b[^>]*\bid="uklb-watch-news"[^>]*>.*?</section>','',content,flags=re.S)
        content=re.sub(r'<script\b[^>]*\bid="uklb-watch-script"[^>]*>\s*</script>','',content,flags=re.S)
        content=content.replace('</head>',STYLE+'</head>',1)
        if '<div class="footer__bottom">' in content:
            content=content.replace('<div class="footer__bottom">',markup+'<div class="footer__bottom">',1)
        else:
            content,changed=re.subn(r'(</div>\s*</footer>)',lambda m:markup+m.group(1),content,count=1)
            if not changed: content=content.replace('</footer>',markup+'</footer>',1)
        relative=path.relative_to(site).as_posix()
        if relative.startswith('stories/'):
            record=videos.get(relative,{})
            panel=video_panel(record)
            if not panel:
                path.write_text(content,encoding='utf-8')
                count+=1
                continue
            # Insert immediately before the written story body; fall back to just after its header.
            content,changed=re.subn(r'(<div\b[^>]*\bclass="[^"]*\barticle-layout\b[^"]*"[^>]*>)',lambda m:panel+m.group(1),content,count=1)
            if not changed:
                content,changed=re.subn(r'(<header\b[^>]*\bclass="[^"]*\barticle-header\b[^"]*"[^>]*>.*?</header>)',lambda m:m.group(1)+panel,content,count=1,flags=re.S)
            if not changed:
                content,changed=re.subn(r'(</h1>)',lambda m:m.group(1)+panel,content,count=1)
            if not changed: raise RuntimeError('Cannot place video panel on '+relative)
            content=content.replace('</head>','<script defer id="uklb-watch-script" src="/assets/uklb-watch.js"></script></head>',1)
            stories+=1
            linked+=int(bool(re.fullmatch(r'[A-Za-z0-9_-]{11}',str(record.get('youtube','')))))
        path.write_text(content,encoding='utf-8')
        count+=1
    if not count: raise RuntimeError('No site footers received newsroom social links')
    print('Added social links to',count,'pages; video panels to',stories,'stories;',linked,'videos linked.')

if __name__=='__main__': publish()
