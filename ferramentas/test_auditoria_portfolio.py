from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from auditoria_portfolio import audit_local, read_rows, head

class PortfolioTests(unittest.TestCase):
    def test_links_and_numbers(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            line = "| 1 | [A](https://github.com/douglascorreacavasso/A) | [Word](01%20-%20A.docx) |"
            (root / "INDICE-ATUALIZADO.md").write_text(line, encoding="utf-8")
            (root / "CONTINUIDADE-56.md").write_text(line, encoding="utf-8")
            rows, missing = audit_local(root)
            self.assertEqual(len(rows), 1)
            self.assertEqual(len(missing), 1)
            (root / "01 - A.docx").write_bytes(b"fixture")
            self.assertEqual(audit_local(root)[1], [])
            (root / "CONTINUIDADE-56.md").write_text(line.replace("/A)", "/B)"), encoding="utf-8")
            with self.assertRaises(ValueError):
                audit_local(root)

    def test_duplicate_number(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "index.md"
            row = "| 1 | [A](https://github.com/douglascorreacavasso/A) | x |\n"
            p.write_text(row * 2, encoding="utf-8")
            with self.assertRaises(ValueError):
                read_rows(p)

    def test_remote_error_is_not_success(self):
        with patch("auditoria_portfolio.urlopen", side_effect=HTTPError("url", 403, "Forbidden", {}, None)):
            self.assertEqual(head("A"), {"status": "http_error", "http_status": 403})

    def test_restricted_or_missing_is_not_deleted(self):
        with patch("auditoria_portfolio.urlopen", side_effect=HTTPError("url", 404, "Not Found", {}, None)):
            self.assertEqual(head("A"), {"status": "not_found_or_restricted", "http_status": 404})

    def test_queue_task_and_broken_evidence(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ref.md").write_text("ok",encoding="utf-8")
            prefix = "| 1 | [A](https://github.com/douglascorreacavasso/A) | "
            (root / "INDICE-ATUALIZADO.md").write_text(prefix+"[Ref](ref.md) | ok |",encoding="utf-8")
            (root / "CONTINUIDADE-56.md").write_text(prefix+"Testar motor | [Prova](missing.md) |",encoding="utf-8")
            rows,missing = audit_local(root)
            self.assertEqual(rows[1]["task"],"Testar motor")
            self.assertEqual(rows[1]["continuity"],"[Prova](missing.md)")
            self.assertEqual(missing,[{"number":1,"path":"missing.md"}])

if __name__ == "__main__":
    unittest.main()
