from hashlib import sha256
import io
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile
from docx import Document
from docx.shared import Inches
from ferramentas.consolidar_word import append_existing, make_section, clean, MARK, DOCXML, build, PRIVATE
import base64
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+W/lkAAAAASUVORK5CYII=")

def fixture():
    doc = Document()
    doc.add_heading("Documento original", 1)
    doc.add_paragraph("Texto que deve permanecer")
    doc.add_picture(io.BytesIO(PNG), width=Inches(0.1))
    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()

class WordTests(unittest.TestCase):
    def test_preservation_and_idempotency(self):
        a = fixture()
        b = append_existing(a, make_section("Teste", "# Atualização\n- Novo recurso", "https://example.org", existing=True))
        result = Document(io.BytesIO(b))
        text = "\n".join(p.text for p in result.paragraphs)
        self.assertIn("Texto que deve permanecer", text)
        self.assertIn(MARK, text)
        self.assertIn("Novo recurso", text)
        self.assertEqual(len(result.inline_shapes), 1)
        with ZipFile(io.BytesIO(a)) as x, ZipFile(io.BytesIO(b)) as y:
            self.assertEqual(x.namelist(), y.namelist())
            for name in x.namelist():
                if name != DOCXML:
                    self.assertEqual(sha256(x.read(name)).digest(), sha256(y.read(name)).digest())
        with self.assertRaises(ValueError):
            append_existing(b, make_section("Teste", "duplicado", "https://example.org"))
    def test_clean(self):
        self.assertEqual(clean("**Nova** [fonte](https://example.org)"), "Nova fonte")
    def test_invalid_revision_and_output(self):
        with TemporaryDirectory() as p:
            root = Path(p)
            with self.assertRaises(ValueError):
                build(root, root/"out", "main")
            with self.assertRaises(ValueError):
                build(root, root, "a"*40)
    def test_private_set(self):
        self.assertEqual(PRIVATE, {4,5,6,8})

if __name__ == "__main__":
    unittest.main()
