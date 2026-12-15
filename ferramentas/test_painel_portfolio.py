import unittest
from painel_portfolio import render

class PanelTests(unittest.TestCase):
    def test_html_and_status(self):
        sha="a"*40
        report={"generated_at_utc":"2026-12-15","projects":[
            {"number":1,"repository":"douglascorreacavasso/A","status":"head_observed","sha":sha},
            {"number":2,"repository":"<script>alert(1)</script>","status":"not_found_or_restricted"}],
            "missing_document_links":[{"number":2,"path":"<img>"}]}
        html=render(report)
        self.assertIn("/commit/"+sha,html)
        self.assertIn("Acesso restrito".lower(),html.lower())
        self.assertNotIn("<script>alert(1)</script>",html)
        self.assertNotIn("<img>",html)
        self.assertIn("&lt;img&gt;",html)
        self.assertIn('data-status="head_observed"',html)

if __name__=="__main__":
    unittest.main()
