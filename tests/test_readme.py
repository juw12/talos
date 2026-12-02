"""The README may only say what the program is: its numbers come from the program, its links lead somewhere."""
import re
import unittest

from talos import __version__, parity
from tests.test_parity import ROOT

TEXT_FILES = {".md", ".py", ".html", ".json", ".js", ".css", ".yml", ".toml", ".txt", ".sql", ".xml", ".java"}
SKIPPED_FOLDERS = {".git", "build", "dist", "node_modules", "__pycache__", ".venv"}


class ReadmeTest(unittest.TestCase):
    def setUp(self):
        self.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def numbers(self, pattern: str) -> list:
        match = re.search(pattern, self.readme, re.S)
        self.assertIsNotNone(match, pattern)
        return [int(number) for number in match.groups()]

    def test_the_feature_counts_are_the_program_s(self):
        counts = parity.counts()
        opencode, hermes = counts["opencode"], counts["hermes"]
        self.assertEqual(self.numbers(r"OpenCode\'s features\*\* \((\d+) features built in, (\d+) through a bridge, (\d+) missing\)"),
                         [opencode["native"], opencode["bridged"], opencode["missing"]])
        self.assertEqual(opencode["untested"], 0)                             # the sentence has no place for it
        self.assertEqual(self.numbers(r"Hermes Agent\'s features\*\* \((\d+) built in, (\d+) through a bridge, (\d+) untested, (\d+)\s+missing\)"),
                         [hermes["native"], hermes["bridged"], hermes["untested"], hermes["missing"]])
        self.assertEqual(self.numbers(r"Its own\*\* \((\d+) features"), [counts["talos"]["native"]])

    def test_the_number_of_tests_and_the_version_are_real(self):
        tests = unittest.TestLoader().discover(str(ROOT / "tests"), top_level_dir=str(ROOT)).countTestCases()
        self.assertEqual(self.numbers(r"The suite has (\d+) tests"), [tests])
        self.assertIn(f"This is version {__version__} ", self.readme)
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertEqual(re.search(r"^## (\S+)", changelog, re.M).group(1), __version__)   # the newest entry
        self.assertIn(f"- {tests} tests", changelog)

    def test_every_link_into_the_repo_leads_to_a_file(self):
        for name in ("README.md", "CHANGELOG.md", "SECURITY.md", "docs/checked.md", "docs/relay.md", "docs/features.md",
                     "docs/install.md"):
            page = ROOT / name
            for target in re.findall(r"\]\(([^)#]+?)(?:#[^)]*)?\)", page.read_text(encoding="utf-8")):
                if re.match(r"[a-z]+:", target):
                    continue                                                  # a web address, not a file here
                self.assertTrue((page.parent / target).exists(), f"{name}: {target}")

    def test_the_demo_on_the_page_is_what_the_site_shows(self):
        site = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        for line in ("Proof: checked (1 file(s) changed; `python area.py` exit 0)", "    area ok"):
            self.assertIn(line, self.readme)
            self.assertIn(line.strip(), site)                                 # the site's run is held to the demo

    def test_text_files_are_plain_utf8(self):
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix not in TEXT_FILES or SKIPPED_FOLDERS & set(path.parts):
                continue
            raw = path.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"{path}: starts with a byte-order mark")
            text = raw.decode("utf-8")                                        # not UTF-8 at all fails here
            self.assertIsNone(re.search("\u00c3[\u00a2\u0192\u201a]|\u00e2\u20ac", text), f"{path}: text read in the wrong encoding")


if __name__ == "__main__":
    unittest.main()
