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
# Document suffix, website path, issue form suffix.
LANGUAGES = (("", "/en", ""), (".zh", "", "_zh"), (".ja", "/ja", "_ja"))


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


def form_fields(fields):
    return [(f["type"], f.get("id"), f.get("validations")) for f in fields]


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
                source.parent == ROOT / "docs"
                or (source.parent == ROOT and source.name.startswith("README.")),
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

    def test_language_switches(self):
        for directory in (ROOT, ROOT / "docs", PROFILE.parent):
            for default in directory.glob("*.md"):
                if "." in default.stem:
                    continue
                versions = [
                    default.with_suffix(f"{suffix}.md") for suffix, _, _ in LANGUAGES
                ]
                for source in versions:
                    with self.subTest(source=source.relative_to(ROOT)):
                        urls = Links(source.read_text(encoding="utf-8")).urls
                        for other in versions:
                            if other != source:
                                absolute = BLOB + other.relative_to(ROOT).as_posix()
                                self.assertTrue(
                                    other.name in urls or absolute in urls,
                                    f"Missing language link to {other.name}",
                                )

    def test_profile_navigation(self):
        for suffix, prefix, form in LANGUAGES:
            profile = PROFILE.with_suffix(f"{suffix}.md")
            with self.subTest(profile=profile.name):
                links = Links(profile.read_text(encoding="utf-8")).urls
                site = "https://www.17ce.com" + prefix
                required = {
                    site if prefix else site + "/",
                    site + "/download#probe",
                    site + "/doc/api",
                    "https://blog.17ce.com/",
                    BLOB + f"docs/README{suffix}.md",
                    BLOB + f"docs/probe{suffix}.md",
                    BLOB + f"CONTRIBUTING{suffix}.md",
                    BLOB + f"CODE_OF_CONDUCT{suffix}.md",
                    BLOB + f"SECURITY{suffix}.md",
                    f"{REPO}/issues/new?template=bug_report{form}.yml",
                    f"{REPO}/issues/new?template=feature_request{form}.yml",
                }
                self.assertFalse(
                    required - links, f"Missing navigation: {required - links}"
                )

    def test_issue_forms(self):
        for kind in ("bug_report", "feature_request"):
            default = read_yaml(f"{kind}.yml")["body"]
            for suffix, _, form in LANGUAGES:
                name = f"{kind}{form}.yml"
                with self.subTest(name=name):
                    fields = read_yaml(name)["body"]
                    self.assertEqual(form_fields(fields), form_fields(default))
                    ids = [f["id"] for f in fields if f["type"] != "markdown"]
                    self.assertEqual(len(ids), len(set(ids)), "Duplicate field ID")
                    self.assertTrue(
                        any(f.get("validations", {}).get("required") for f in fields)
                    )
                    urls = set()
                    for field in fields:
                        if field["type"] == "markdown":
                            urls.update(Links(field["attributes"]["value"]).urls)
                    if kind == "bug_report":
                        self.assertIn(BLOB + f"SECURITY{suffix}.md", urls)
                    for url in urls:
                        self.check_link(TEMPLATES / name, url)

    def test_feedback_channels(self):
        config = read_yaml("config.yml")
        self.assertIs(config["blank_issues_enabled"], False)
        contacts = config["contact_links"]
        self.assertIn(BLOB + "SECURITY.md", [link["url"] for link in contacts])
        for link in contacts:
            self.assertTrue(link["name"] and link["about"])
            self.check_link(TEMPLATES / "config.yml", link["url"])
