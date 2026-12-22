import tempfile
import unittest
from pathlib import Path

import assemble


class Assemble(unittest.TestCase):
    def test_every_site_is_published_at_its_address(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "_site"
            assemble.assemble(out)
            home = (out / "index.html").read_text(encoding="utf-8")
            for path in ("money", "invest", "market", "politics", "scams", "exams", "cricket", "health", "careers"):
                self.assertIn(f'href="./{path}/"', home)
                self.assertTrue((out / path / "index.html").is_file())
                self.assertIn(f'count.js" data-site="{path}"', (out / path / "index.html").read_text(encoding="utf-8"))
            self.assertIn("<title>My money rules</title>", (out / "money/index.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
