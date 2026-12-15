# UK Live Brief readership analytics

The website uses the existing GA4 property and explicit analytics consent. The deployment inserts analytics only into the built Pages artifact. No private data or credentials are published.

## Private reporting setup
1. Verify ownership and website URL of the measurement ID in GA4 Admin > Data streams. Configure repository variable GA4_MEASUREMENT_ID to the verified ID; remove the legacy fallback only after confirmation. Do not create a duplicate property.
2. GA4 Admin: UK reporting timezone, GBP, disable Google Signals and advertising personalization. Disable enhanced measurement events that duplicate or disclose URLs, particularly automatic page views/history changes, scroll, outbound clicks, site search, form interactions and file downloads.
3. Register event-scoped custom dimensions: article_id, article_category, placement, slide_position, scroll_depth, trend_id. Keep article_id and trend_id out of high-cardinality aggregate reports where practical; use page path/title for article rankings.
4. Build private Looker Studio report using the verified GA4 property: total users, sessions, sessions per user, returning users, page views, average engagement time, story path/title rankings, traffic channels, custom events. Use GA4 Realtime for current users; no public dashboard. Use event count ratio carousel_click / carousel_impression with identical filters; repeat clicks and immediate clicks can exceed the deduplicated impression count. Label counts accordingly.
5. Connect verified Search Console property and submit sitemap. For daily reporting use authenticated read-only GA4 Data API, UK date boundaries, and private credentials. No automated delivery is active until authenticated access and a successful test.

## Event schema
- article_view: local /stories/slug.html opened with analytics consent.
- article_engaged: 30 seconds in visible document, not proof of attention.
- article_scroll: 50 or 90 percent of article body reached, once each.
- headline_click: homepage article link outside carousel/trending.
- carousel_impression: >=50% visible for one continuous second in visible tab, deduplicated per story or trend per page load.
- carousel_click: carousel link activated.
- trending_click: link to trending page or local headline in trending area.
- advertise_click and subscribe_click: navigation intent, not an enquiry or paid conversion.
- page_view: existing consent-only event.

Campaign fields whitelist values only: utm_source=facebook|instagram|whatsapp|linkedin|reddit|newsletter|x|twitter|email|threads; utm_medium=social|email|referral|organic_social; utm_campaign=daily_news|breaking_news|weekly_digest|newsletter|editorial|launch. Other values are intentionally ignored; no free-form query strings or referral paths.

## Live acceptance tests
- Fresh incognito visit: before consent and after reject, no Google Analytics script or collection requests.
- Accept analytics: one page_view; open a story: one article_view; scroll and stay visible for 30 seconds: inspect custom events in GA4 DebugView/Realtime.
- Homepage carousel: view for one second, change slide, click; repeat same slide should not duplicate impressions on that page.
- Withdraw via footer Analytics settings; check analytics cookies and no further collection.
- Confirm campaign source and medium with approved test link.
- Confirm metrics in private reports; do not report zero as confirmed when access or collection is unverified.
