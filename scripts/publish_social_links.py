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
.uklb-watch{box-sizing:border-box;max-width:100%;min-width:0;background:#101b2b;color:#f8f7f3;border-top:4px solid #e3bc72;margin:28px 0;padding:clamp(16px,3vw,28px);border-radius:4px;font-family:DM Sans,Arial,sans-serif}
.uklb-watch *{box-sizing:border-box}.uklb-watch h2{color:#fff;font-size:clamp(1.4rem,3vw,2rem);line-height:1.15;margin:0 0 10px;font-family:inherit;font-weight:800}.uklb-watch p{color:#d4deea;font-size:.96rem;line-height:1.55;margin:0 0 12px}.uklb-watch .uklb-watch-kicker{color:#e3bc72;font-size:.75rem;letter-spacing:.11em;text-transform:uppercase;font-weight:800;margin:0 0 6px}
.uklb-watch-grid{display:grid;grid-template-columns:minmax(0,250px) minmax(0,1fr);gap:24px;align-items:center}.uklb-watch-grid--pending{display:block}
.uklb-player{width:100%;max-width:250px;aspect-ratio:9/16;position:relative;background:#080e16;overflow:hidden;border:1px solid #4c5d72;border-radius:4px;margin:0 auto}
.uklb-player iframe{display:block;width:100%;height:100%;border:0;position:absolute;inset:0}
.uklb-play{cursor:pointer;width:100%;height:100%;border:0;background:linear-gradient(145deg,#23364e,#0a111d);padding:18px;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:14px;text-align:center;font:inherit;font-weight:800;min-height:0}
.uklb-play-icon{display:grid;place-items:center;width:70px;height:70px;border-radius:50%;background:#df303b;color:white;font-size:32px;line-height:1}.uklb-player small{font-weight:400;color:#cbd6e3;font-size:.8rem}
.uklb-watch a.uklb-video-cta{display:inline-flex;align-items:center;background:#e3bc72;color:#101b2b!important;font-weight:800;text-decoration:none;padding:12px 16px;border-radius:3px;min-height:44px;max-width:100%;overflow-wrap:anywhere}
.uklb-watch .uklb-watch-note{font-size:.8rem;color:#c5d0db;margin-top:10px}.uklb-platform-options{border-top:1px solid #3c4a5d;margin-top:20px;padding-top:16px}.uklb-platform-options h3{font-size:1rem;font-family:inherit;color:#fff;margin:0 0 8px}.uklb-platform-links{display:flex;flex-wrap:wrap;gap:8px;min-width:0}.uklb-platform-links a{display:inline-flex;align-items:center;min-height:42px;background:#1b2b40;border:1px solid #52627a;color:#f8f7f3!important;border-radius:3px;padding:8px 12px;text-decoration:none;font-size:.88rem;overflow-wrap:anywhere}.uklb-watch a:hover,.uklb-play:hover{filter:brightness(1.15)}.uklb-watch a:focus-visible,.uklb-play:focus-visible{outline:3px solid #e3bc72;outline-offset:3px}
@media(max-width:600px){.uklb-watch-grid{grid-template-columns:minmax(0,1fr);gap:18px}.uklb-player{max-width:230px}.uklb-watch{margin:20px 0}.uklb-watch .uklb-video-cta{width:100%;justify-content:center}}
 
/* Compact editorial video strip; expanded only on request. */
.uklb-watch{margin:14px 0;padding:8px 12px;border-top-width:2px}
.uklb-watch details{min-width:0;margin:0}
.uklb-watch summary{cursor:pointer;color:#fff;font-size:.92rem;font-weight:700;padding:8px 0;line-height:1.4}
.uklb-watch summary:focus-visible{outline:2px solid #e3bc72;outline-offset:2px}
.uklb-watch-grid{grid-template-columns:minmax(0,180px) minmax(0,1fr);gap:12px;padding:10px 0}
.uklb-player{max-width:180px}
.uklb-watch h2{font-size:1rem;margin:0 0 6px}
.uklb-watch p{font-size:.85rem;margin:0 0 8px}
.uklb-watch .uklb-watch-kicker{display:none}
.uklb-platform-options{margin:0;padding:0;border:0}
.uklb-platform-links{padding:4px 0 8px}
.uklb-platform-links a{min-height:36px;padding:6px 9px}
.uklb-watch a.uklb-video-cta{font-size:.85rem;padding:8px 12px;min-height:36px}
.uklb-watch-grid--pending{padding:6px 0}
@media(max-width:600px){.uklb-watch{margin:12px 0;padding:6px 10px}.uklb-watch-grid{grid-template-columns:minmax(0,1fr)}.uklb-player{max-width:180px}}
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
  const details = iframe.closest('details');
  if (details) details.addEventListener('toggle', () => { if (!details.open && iframe.isConnected) iframe.replaceWith(button); });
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
    verified = isinstance(video,str) and bool(re.fullmatch(r'[A-Za-z0-9_-]{11}',video))
    channel = dict(PROFILES)['YouTube']+' /shorts'.replace(' ','')
    if verified:
        player = '<div class="uklb-player"><button class="uklb-play" type="button" data-youtube-id="'+escape(video,quote=True)+'" aria-label="Play this news video on YouTube"><span class="uklb-play-icon" aria-hidden="true">▶</span><span>Play news video</span><small>Loads YouTube only when clicked</small></button></div>'
        text = '<div><div class="uklb-watch-kicker">UKLB VIDEO NEWS</div><h2 id="uklb-watch-title">Watch the news</h2><p>Watch the video report, then read the complete article and sources below.</p>'+href('https://www.youtube.com/shorts/'+video,'Open this video on YouTube ↗','uklb-video-cta')+'<p class="uklb-watch-note">Playing the embedded video connects to YouTube. YouTube’s privacy policy applies.</p></div>'
        primary = '<div class="uklb-watch-grid">'+player+text+'</div>'
    else:
        primary = '<div class="uklb-watch-grid uklb-watch-grid--pending"><div class="uklb-watch-kicker">UKLB VIDEO NEWS</div><h2 id="uklb-watch-title">Watch the news</h2><p>A video for this article has not yet been linked. Read the full report below or explore the latest UKLB news videos.</p>'+href(channel,'Browse UKLB YouTube Shorts ↗','uklb-video-cta')+'</div>'
    direct = record.get('platforms',{}) if isinstance(record,dict) else {}
    if not isinstance(direct,dict): direct={}
    buttons = []
    for label,url in PROFILES:
        if label in ('YouTube','WhatsApp'): continue
        post = safe_post_url(label,direct.get(label))
        buttons.append(href(post or url, ('Watch on ' if post else 'Follow on ')+label+' ↗'))
    heading = 'Watch this news report' if verified else 'Browse UKLB video news'
    return '<section id="uklb-watch-news" class="uklb-watch" aria-label="UKLB video news"><details class="uklb-video-details"><summary>'+heading+'</summary>'+primary+'</details><details class="uklb-platform-options"><summary>More platforms</summary><div class="uklb-platform-links">'+''.join(buttons)+'</div></details></section>'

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
