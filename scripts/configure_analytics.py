"""Add the optional first-party consent UI to the final Pages artifact, never to the source HTML."""

import os
from pathlib import Path
import re
import sys

SITE = Path(__file__).resolve().parents[1] / "site"
ENV_KEY = "GA4_MEASUREMENT_ID"
TAG = "data-measurement-id"
NOTICE = '''<section aria-labelledby="website-analytics"><h2 id="website-analytics">Optional website analytics</h2>
<p>If you accept analytics, UK Live Brief uses Google Analytics to estimate reader numbers and count article views. Analytics are not required to read the site. With consent, we also measure article engagement, reading progress, clicks on headlines and featured news, and approved campaign labels. We do not use this information to create individual reader profiles. We do not enable advertising features or send the query string in the page address. The tag receives only the referring site's origin, not the full link.</p>
<p>The <code>_ga</code> and <code>_ga_*</code> first-party cookies distinguish browsers and preserve session state. Use the Analytics settings button on any page to reject analytics or withdraw a previous choice. The site remembers that choice for up to 180 days.</p>
<p>Read <a href="https://policies.google.com/technologies/partner-sites">how Google handles data from sites that use its services</a>.</p></section>'''

def configure(site: Path, measurement_id: str) -> int:
    if not measurement_id:
        return 0
    if not re.fullmatch(r"G-[A-Z0-9]{6,20}", measurement_id):
        raise ValueError(f"{ENV_KEY} must be a GA4 Measurement ID beginning G-")
    files = sorted(site.rglob("*.html"))
    if not files or site / "privacy.html" not in files:
        raise ValueError("The Pages artifact must include a privacy page")
    writes = []
    for page in files:
        src = page.read_text(encoding="utf-8")
        if TAG in src:
            raise ValueError(f"Analytics already configured: {page.name}")
        rel = "../" * (len(page.relative_to(site).parts) - 1)
        tags = (f'<link rel="stylesheet" href="{rel}assets/analytics.css">\n'
                f'<script defer src="{rel}assets/analytics.js" {TAG}="{measurement_id}"></script>\n')
        rendered, hits = re.subn(r"</head\s*>", lambda m: tags + m.group(), src, count=1, flags=re.I)
        if not hits:
            raise ValueError(f"Cannot locate the head in {page.name}")
        if page == site / "privacy.html":
            rendered, hits = re.subn(r"</main\s*>", lambda m: '<div class="container inside-main-section privacy-content">' + NOTICE + "</div>" + m.group(), rendered, count=1, flags=re.I)
            if not hits:
                raise ValueError("Cannot locate the privacy notice")
        writes.append((page, rendered))
    for page, rendered in writes:
        page.write_text(rendered, encoding="utf-8")
    return len(writes)

if __name__ == "__main__":
    # Optional path for isolated smoke tests; production always uses the default.
    count = configure(Path(sys.argv[1]) if len(sys.argv) > 1 else SITE, os.getenv(ENV_KEY, "").strip())
    print(f"Analytics consent UI installed on {count} pages" if count else "Analytics disabled (no GA4 measurement ID).")
