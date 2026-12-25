import re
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
            for path in ("money", "invest", "market", "politics", "scams", "exams", "cricket", "health", "careers", "my"):
                self.assertIn(f'href="./{path}/"', home)
                self.assertTrue((out / path / "index.html").is_file())
                self.assertIn(f'count.js" data-site="{path}"', (out / path / "index.html").read_text(encoding="utf-8"))
            self.assertIn("<title>My money rules: ", (out / "money/index.html").read_text(encoding="utf-8"))

    def test_the_front_page_knows_where_each_site_saves_choices(self):
        home = Path("sites/home/site/index.html").read_text(encoding="utf-8")
        for page in Path("sites").glob("*/site/index.html"):
            key = re.search(r"^key:'(\w+)'", page.read_text(encoding="utf-8"), re.M)
            if key:
                self.assertIn(f"'{key[1]}'", home)


if __name__ == "__main__":
    unittest.main()
