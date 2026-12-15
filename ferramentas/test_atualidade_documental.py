import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from atualidade_documental import compare, render_md, FOLDER, OWNER, PRIVATE_MARKER, PUBLIC_MARKER

class DriftTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / FOLDER).mkdir(parents=True)
        (self.root/"INDICE-ATUALIZADO.md").write_text(
            f"| 1 | [A](https://github.com/{OWNER}/A) | ref |\n"
            f"| 2 | [B](https://github.com/{OWNER}/B) | ref |\n", encoding="utf-8")
        self.a = self.root/FOLDER/"01 - A.md"
        self.a.write_text(f"{PUBLIC_MARKER}\n[HEAD fixado](https://github.com/{OWNER}/A/commit/{'a'*40})\n",encoding="utf-8")
        (self.root/FOLDER/"02 - B.md").write_text(PRIVATE_MARKER, encoding="utf-8")
        self.audit = {"projects":[{"number":1,"repository":OWNER+"/A","status":"head_observed","sha":"a"*40},
                                   {"number":2,"repository":OWNER+"/B","status":"head_observed","sha":"b"*40}]}
    def test_same_and_private(self):
        r=compare(self.root,self.audit)
        self.assertEqual(r["counts"]["aligned"],1)
        self.assertEqual(r["counts"]["private_omitted"],1)
        self.assertNotIn("observed_sha",r["projects"][1])
        self.assertNotIn("b"*40, render_md(r))
    def test_changed(self):
        self.audit["projects"][0]["sha"]="c"*40
        r=compare(self.root,self.audit)
        self.assertEqual(r["counts"]["changed"],1)
        self.assertIn("c"*40, render_md(r))
    def test_unknown_is_not_changed(self):
        self.audit["projects"][0]["status"]="http_error"
        self.assertEqual(compare(self.root,self.audit)["counts"]["unobserved"],1)
    def test_malformed_reference(self):
        self.a.write_text(PUBLIC_MARKER+"\ninvalid",encoding="utf-8")
        self.assertEqual(compare(self.root,self.audit)["counts"]["invalid_baseline"],1)
    def test_wrong_repository(self):
        self.audit["projects"][0]["repository"]=OWNER+"/B"
        with self.assertRaises(ValueError): compare(self.root,self.audit)
    def test_duplicate_number(self):
        self.audit["projects"].append(self.audit["projects"][0])
        with self.assertRaises(ValueError): compare(self.root,self.audit)
    def test_missing_file(self):
        self.a.unlink()
        self.assertEqual(compare(self.root,self.audit)["counts"]["no_baseline"],1)

if __name__ == "__main__":
    unittest.main()
