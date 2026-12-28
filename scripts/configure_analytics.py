"""Add the optional first-party consent UI to the final Pages artifact, never to the source HTML."""

import os
from pathlib import Path
import re
import sys

SITE = Path(__file__).resolve().parents[1] / "site"
ENV_KEY = "GA4_MEASUREMENT_ID"
TAG = "data-measurement-id"
METRICOOL_TAG = "data-metricool-hash"
METRICOOL_ENV_KEY = "METRICOOL_TRACKING_HASH"
GA_NOTICE = '''<section aria-labelledby="website-analytics"><h2 id="website-analytics">Optional website analytics</h2>
<p>If you accept analytics, UK Live Brief uses Google Analytics to estimate reader numbers and count article views. Analytics are not required to read the site. With consent, we also measure article engagement, reading progress, clicks on headlines and featured news, and approved campaign labels. We do not use this information to create individual reader profiles. We do not enable advertising features or send the query string in the page address. The tag receives only the referring site's origin, not the full link.</p>
<p>The <code>_ga</code> and <code>_ga_*</code> first-party cookies distinguish browsers and preserve session state. Use the Analytics settings button on any page to reject analytics or withdraw a previous choice. The site remembers that choice for up to 180 days.</p>
<p>Read <a href="https://policies.google.com/technologies/partner-sites">how Google handles data from sites that use its services</a>.</p></section>'''

METRICOOL_NOTICE = '''<p>With your analytics permission, UK Live Brief also uses Metricool to count visits and pages read and to estimate country of readership. Metricool says its visit tracker uses no cookies or unique visitor identifiers and does not retain IP addresses; it processes IP addresses during connections to estimate country. Its visit counts are aggregated for website reporting. Metricool receives the page address and connection information when you consent. We skip its tracker on pages with unrecognised query parameters. <a href="https://help.metricool.com/use-of-cookies-in-metricool-v5dg7">Read Metricool’s explanation of its visit tracker</a> and <a href="https://metricool.com/privacy-policy/">its privacy policy</a>.</p>'''


def configure(site: Path, measurement_id: str, metricool_hash: str = "") -> int:
    if not measurement_id and not metricool_hash:
        return 0
    if measurement_id and not re.fullmatch(r"G-[A-Z0-9]{6,20}", measurement_id):
        raise ValueError(f"{ENV_KEY} must be a GA4 Measurement ID beginning G-")
    if metricool_hash and not re.fullmatch(r"[a-f0-9]{32}", metricool_hash):
        raise ValueError(f"{METRICOOL_ENV_KEY} must be a 32-character lowercase hexadecimal tracking hash")
    if measurement_id:
        notice = GA_NOTICE
        if metricool_hash:
            notice = notice.replace("</section>", METRICOOL_NOTICE + "</section>")
    else:
        notice = '<section aria-labelledby="website-analytics"><h2 id="website-analytics">Optional website analytics</h2>' + METRICOOL_NOTICE + '<p>Use Analytics settings on any page to refuse or withdraw consent. Your choice is remembered for up to 180 days. Analytics are not required to read the site.</p></section>'
    files = sorted(site.rglob("*.html"))
    if not files or site / "privacy.html" not in files:
        raise ValueError("The Pages artifact must include a privacy page")
    writes = []
    for page in files:
        src = page.read_text(encoding="utf-8")
        if TAG in src or METRICOOL_TAG in src or "tracker.metricool.com/resources/be.js" in src:
            raise ValueError(f"Analytics already configured: {page.name}")
        rel = "../" * (len(page.relative_to(site).parts) - 1)
        attrs = (f' {TAG}="{measurement_id}"' if measurement_id else "") + (f' {METRICOOL_TAG}="{metricool_hash}"' if metricool_hash else "")
        cache_version = "?v=2" if metricool_hash else ""
        tags = (f'<link rel="stylesheet" href="{rel}assets/analytics.css">\n'
                f'<script defer src="{rel}assets/analytics.js{cache_version}"{attrs}></script>\n')
        rendered, hits = re.subn(r"</head\s*>", lambda m: tags + m.group(), src, count=1, flags=re.I)
        if not hits:
            raise ValueError(f"Cannot locate the head in {page.name}")
        if page == site / "privacy.html":
            rendered, hits = re.subn(r"</main\s*>", lambda m: '<div class="container inside-main-section privacy-content">' + notice + "</div>" + m.group(), rendered, count=1, flags=re.I)
            if not hits:
                raise ValueError("Cannot locate the privacy notice")
        writes.append((page, rendered))
    for page, rendered in writes:
        page.write_text(rendered, encoding="utf-8")
    return len(writes)

if __name__ == "__main__":
    # Optional path for isolated smoke tests; production always uses the default.
    count = configure(Path(sys.argv[1]) if len(sys.argv) > 1 else SITE, os.getenv(ENV_KEY, "").strip(), os.getenv(METRICOOL_ENV_KEY, "").strip())
    print(f"Analytics consent UI installed on {count} pages" if count else "Analytics disabled (no analytics provider configured).")
