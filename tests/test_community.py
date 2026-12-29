"""Offline checks for GitHub's organization profile and community files."""

import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / ".github/ISSUE_TEMPLATE"
REPO = "https://github.com/17ce-com/.github"
BLOB = f"{REPO}/blob/master/"
PROFILE = ROOT / "profile/README.md"


class Links(HTMLParser):
    def __init__(self, markdown):
        super().__init__()
        self.urls = set()
        self.feed(
            MarkdownIt("commonmark", {"html": True}).enable("table").render(markdown)
        )
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag in ("a", "img"):
            self.urls.add(dict(attrs).get("href" if tag == "a" else "src", ""))


def read_yaml(name):
    return yaml.safe_load((TEMPLATES / name).read_text(encoding="utf-8"))


class CommunityTests(unittest.TestCase):
    def check_link(self, source, url):
        self.assertTrue(url, "Empty link")
        parts = urlsplit(url)
        if url.startswith(BLOB):
            target = ROOT / unquote(parts.path.split("/blob/master/", 1)[1])
        elif url.startswith(f"{REPO}/issues/new?"):
            template = parse_qs(parts.query)["template"][0]
            target = TEMPLATES / template
        elif parts.scheme or parts.netloc:
            self.assertEqual(parts.scheme, "https")
            self.assertTrue(parts.hostname)
            self.assertFalse(url.startswith(f"{REPO}/blob/"), "Check default branch")
            return
        else:
            self.assertTrue(
                source.parent == ROOT / "docs" or source == ROOT / "README.md",
                "Use absolute URLs in shared files and the profile",
            )
            target = source.parent / unquote(parts.path) if parts.path else source
        self.assertTrue(target.resolve().is_relative_to(ROOT))
        self.assertTrue(target.is_file(), f"Missing file: {target}")

    def test_document_links(self):
        for directory in (ROOT, ROOT / "docs", PROFILE.parent, ROOT / ".github"):
            for source in directory.glob("*.md"):
                for url in Links(source.read_text(encoding="utf-8")).urls:
                    with self.subTest(source=source.name, url=url):
                        self.check_link(source, url)

    def test_profile_navigation(self):
        links = Links(PROFILE.read_text(encoding="utf-8")).urls
        required = {
            "https://www.17ce.com/",
            "https://www.17ce.com/download#probe",
            "https://www.17ce.com/doc/api",
            "https://blog.17ce.com/",
            BLOB + "docs/README.md",
            BLOB + "CONTRIBUTING.md",
            BLOB + "SECURITY.md",
            f"{REPO}/issues/new?template=bug_report.yml",
            f"{REPO}/issues/new?template=feature_request.yml",
        }
        self.assertFalse(required - links, f"Missing navigation: {required - links}")

    def test_issue_forms(self):
        for name in ("bug_report.yml", "feature_request.yml"):
            with self.subTest(name=name):
                fields = read_yaml(name)["body"]
                inputs = [f for f in fields if f["type"] != "markdown"]
                ids = [f["id"] for f in inputs]
                self.assertEqual(len(ids), len(set(ids)), "Duplicate field ID")
                self.assertTrue(
                    any(f.get("validations", {}).get("required") for f in inputs)
                )
                for field in fields:
                    if field["type"] == "markdown":
                        for url in Links(field["attributes"]["value"]).urls:
                            self.check_link(TEMPLATES / name, url)

    def test_feedback_channels(self):
        config = read_yaml("config.yml")
        self.assertIs(config["blank_issues_enabled"], False)
        contacts = config["contact_links"]
        self.assertIn(BLOB + "SECURITY.md", [link["url"] for link in contacts])
        for link in contacts:
            self.assertTrue(link["name"] and link["about"])
            self.check_link(TEMPLATES / "config.yml", link["url"])
