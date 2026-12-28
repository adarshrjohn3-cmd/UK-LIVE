import datetime as dt
import io
import tempfile
import unittest
from pathlib import Path
try:
    from scripts import parliament_desk as desk
except ImportError:
    import parliament_desk as desk

class ParliamentDeskTests(unittest.TestCase):
    def test_filters_and_deduplicates(self):
        now=dt.datetime(2026,12,28,12,tzinfo=dt.timezone.utc)
        kind="Written ministerial statements"
        def item(title, url, date):
            return f"<item><title>{title}</title><link>{url}</link><pubDate>{date}</pubDate></item>"
        base="https://questions-statements.parliament.uk/written-statements/detail/2026-12-17/"
        day="Thu, 17 Dec 2026 00:00:00 GMT"
        raw="<rss><channel>"+item("Immigration update",base+"HCWS1",day)+item("Immigration update",base+"HLWS1",day)+item("Bad URL","https://evil.example/x",day)+item("Future",base+"HCWS2","Tue, 29 Dec 2026 00:00:00 GMT")+item("Old",base+"HCWS3","Tue, 1 Dec 2026 00:00:00 GMT")+"</channel></rss>"
        rows=desk.read_items(io.BytesIO(raw.encode()),kind,now)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["url"],base+"HCWS1")

    def test_bill_atom_updated(self):
        raw=b'<rss xmlns:atom="http://www.w3.org/2005/Atom"><channel><item><title>Health Bill</title><link>https://bills.parliament.uk/bills/4124</link><atom:updated>2026-12-24T12:33:40Z</atom:updated></item></channel></rss>'
        rows=desk.read_items(io.BytesIO(raw),"Public bill updates",dt.datetime(2026,12,28,tzinfo=dt.timezone.utc))
        self.assertEqual(len(rows),1)
        self.assertIn("does not mean",rows[0]["note"])

    def test_publish_idempotent_and_escapes(self):
        kind="Public bill updates"
        data={"checked_at":"2026-12-28T12:00:00Z","sources":{x:{"status":"ok"} for x in desk.FEEDS},"items":[{"kind":kind,"title":"<script>test</script>","url":"https://bills.parliament.uk/bills/4124","published_at":"2026-12-24T12:00:00Z","note":desk.NOTES[kind]}]}
        with tempfile.TemporaryDirectory() as root:
            site=Path(root)
            (site/"categories").mkdir()
            page=site/"categories/politics.html"
            page.write_text("<main><p>Existing coverage</p></main>")
            desk.publish(data,site)
            desk.publish(data,site)
            result=page.read_text()
            self.assertEqual(result.count(desk.START),1)
            self.assertIn("Existing coverage",result)
            self.assertIn("&lt;script&gt;test&lt;/script&gt;",result)
            self.assertNotIn("<script>",result)

if __name__=="__main__":
    unittest.main()
