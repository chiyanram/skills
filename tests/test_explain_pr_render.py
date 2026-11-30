"""explain-pr's render.py: explain.md becomes explain.html beside it, with the Markdown held as text for the browser."""
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "plugins" / "toolbox" / "skills" / "explain-pr" / "scripts"
spec = importlib.util.spec_from_file_location("render", SCRIPTS / "render.py")
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)


class RenderTest(unittest.TestCase):
    def page(self, markdown: str) -> str:
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "explain.md"
            source.write_text(markdown)
            self.assertEqual(render.main([str(source)]), 0)
            return source.with_suffix(".html").read_text()

    def test_writes_the_page_beside_the_source_with_its_title(self):
        page = self.page("# fix(api): keep the <old> id\n\nHead: `abc1234`\n")
        self.assertIn("<title>fix(api): keep the &lt;old&gt; id</title>", page)
        self.assertIn("Head: `abc1234`", page)

    def test_a_script_tag_in_the_source_cannot_end_the_source_block(self):
        page = self.page("# t\n\nA PR body quoted: </script><script>alert(1)</script>\n")
        source = re.search(r'<script type="text/markdown" id="source">(.*?)</script>', page, re.S).group(1)
        self.assertIn("alert(1)", source)

    def test_every_placeholder_is_filled(self):
        self.assertNotIn("{{", self.page("# t\n"))

    def test_each_library_is_pinned_with_an_integrity_hash(self):
        tags = re.findall(r"<script src=[^>]+>", (SCRIPTS / "page.html").read_text())
        self.assertEqual(len(tags), 4)
        for tag in tags:
            self.assertRegex(tag, r'@\d+\.\d+\.\d+/')
            self.assertIn('integrity="sha384-', tag)

    def test_the_page_sanitizes_before_it_writes_html(self):
        self.assertIn("DOMPurify.sanitize(marked.parse(", (SCRIPTS / "page.html").read_text())


if __name__ == "__main__":
    unittest.main()
