import json
from pathlib import Path
import tempfile
import unittest
from scripts import editorial_headlines as h

class HeadlineReviewTests(unittest.TestCase):
    def test_verified_title_only_for_exact_source_and_original(self):
        row={"article_path":"stories/test.html","title":"Original","url":"https://www.gov.uk/news/a"}
        approved={"stories/test.html":{"old":"Original","new":"New consequence","source":row["url"]}}
        self.assertEqual(h.revised_title(row,approved),"New consequence")
        self.assertIsNone(h.revised_title(dict(row,title="Changed"),approved))
        self.assertIsNone(h.revised_title(dict(row,url="https://www.gov.uk/news/b"),approved))

    def test_traffic_alert_never_infers_closure(self):
        row={"kind":"London road disruption","title":"London traffic: A20 Lee High Road — Works","abstract":"Temporary traffic signals in operation"}
        self.assertEqual(h.traffic_headline(row),"London traffic alert: A20 Lee High Road — works")
        self.assertNotIn("closure",h.traffic_headline(row))
        self.assertIsNone(h.traffic_headline(dict(row,kind="General")))

    def test_product_warning_requires_named_risk_on_official_source(self):
        row={"title":"Product Recall: Example","abstract":"Product Recall for Example presenting a serious chemical risk.","url":"https://www.gov.uk/product-safety-alerts/example"}
        self.assertEqual(h.safety_headline(row),"Product Recall: Example — serious chemical risk")
        self.assertIsNone(h.safety_headline(dict(row,title=h.safety_headline(row))))
        self.assertIsNone(h.safety_headline(dict(row,abstract="Product has been withdrawn")))
        self.assertIsNone(h.safety_headline(dict(row,url="https://unknown.example/")))

    def test_links_preserve_original_external_source_title_and_cta(self):
        changes={"stories/test.html":("Old & news","New & news")}
        html='<a href="../stories/test.html">Old &amp; news</a><a href="https://www.gov.uk/stories/test.html">Old &amp; news</a><a href="../stories/test.html">Read more</a>'
        result=h.rewrite_links(html,changes)
        self.assertIn('href="../stories/test.html">New &amp; news',result)
        self.assertIn('href="https://www.gov.uk/stories/test.html">Old &amp; news',result)
        self.assertIn('href="../stories/test.html">Read more',result)
        self.assertIn("New &amp; news",h.rewrite_links('<h2><a href="stories/test.html">Alternate hero title</a></h2>',changes))

    def test_publish_keeps_path_date_and_body(self):
        with tempfile.TemporaryDirectory() as tmp:
            site=Path(tmp)
            (site/"stories").mkdir(); (site/"data").mkdir()
            row={"title":"Old title","article_path":"stories/test.html","url":"https://www.gov.uk/news/abc","published_at":"2026-12-21T11:00:00Z","abstract":"Untouched description"}
            (site/"data/news.json").write_text(json.dumps({"items":[row]}))
            (site/"index.html").write_text('<h2><a href="stories/test.html">Old title</a></h2>')
            (site/"stories/test.html").write_text('<title>Old title | UK Live Brief</title><meta property="og:title" content="Old title"><h1>Old title</h1><script type="application/ld+json">{"@type":"NewsArticle","headline":"Old title","datePublished":"today"}</script><p>Old title is the source’s title.</p>',encoding="utf-8")
            p=site/"review.json"; p.write_text(json.dumps([{"path":row["article_path"],"source":row["url"],"old":row["title"],"new":"New risk & consequence"}]))
            h.publish(site,p)
            actual=json.loads((site/"data/news.json").read_text())["items"][0]
            self.assertEqual(actual,dict(row,title="New risk & consequence"))
            self.assertIn("New risk &amp; consequence",(site/"index.html").read_text())
            article=(site/"stories/test.html").read_text()
            self.assertIn("<h1>New risk &amp; consequence</h1>",article)
            self.assertIn('"headline":"New risk & consequence"',article)
            self.assertIn("<p>Old title is the source’s title.</p>",article)
            h.publish(site,p)
            self.assertEqual(json.loads((site/"data/news.json").read_text())["items"][0],actual)
if __name__=="__main__":
    unittest.main()
