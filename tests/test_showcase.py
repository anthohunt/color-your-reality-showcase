"""Checks for the showcase content: links, images, diagrams, README parity."""

import os
import re
import unittest
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "fr": ROOT / "README.fr.md"}
SVG_NS = "{http://www.w3.org/2000/svg}"
MAX_IMAGE_BYTES = 1_000_000
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")


def links(path):
    return LINK.findall(path.read_text(encoding="utf-8"))


class LocalLinks(unittest.TestCase):
    def test_local_links_and_images_exist(self):
        for name, path in READMES.items():
            for target in links(path):
                if re.match(r"https?://", target):
                    continue
                with self.subTest(readme=name, target=target):
                    self.assertTrue((ROOT / target.split("#")[0]).is_file())

    def test_every_doc_file_is_used(self):
        used = {t for p in READMES.values() for t in links(p)}
        for f in (ROOT / "docs").iterdir():
            if f.suffix in {".svg", ".webp", ".png", ".gif"}:
                with self.subTest(file=f.name):
                    self.assertIn(f"docs/{f.name}", used)


class Images(unittest.TestCase):
    def test_images_stay_light(self):
        for f in (ROOT / "docs").iterdir():
            if f.suffix in {".svg", ".webp", ".png", ".gif"}:
                with self.subTest(file=f.name):
                    self.assertLess(f.stat().st_size, MAX_IMAGE_BYTES)

    def test_webp_files_are_animated_webp(self):
        for f in (ROOT / "docs").glob("*.webp"):
            head = f.read_bytes()[:64]
            with self.subTest(file=f.name):
                self.assertEqual(head[:4], b"RIFF")
                self.assertEqual(head[8:12], b"WEBP")
                self.assertIn(b"ANIM", f.read_bytes()[:4096])

    def test_diagrams_are_valid_and_accessible(self):
        for f in (ROOT / "docs").glob("*.svg"):
            with self.subTest(file=f.name):
                root = ET.parse(f).getroot()
                self.assertEqual(root.get("role"), "img")
                self.assertTrue(root.findtext(f"{SVG_NS}title"))
                self.assertTrue(root.findtext(f"{SVG_NS}desc"))
                empty = [t for t in root.iter(f"{SVG_NS}text") if not (t.text or "").strip()]
                self.assertEqual(empty, [])

    def test_diagrams_have_same_structure(self):
        ids = {}
        for f in (ROOT / "docs").glob("architecture*.svg"):
            ids[f.name] = [e.get("id") for e in ET.parse(f).getroot().iter() if e.get("id")]
        self.assertEqual(len(set(map(tuple, ids.values()))), 1, ids)


class ReadmeParity(unittest.TestCase):
    def headings(self, path):
        return re.findall(r"^#{1,3} ", path.read_text(encoding="utf-8"), re.M)

    def test_same_number_of_sections(self):
        self.assertEqual(self.headings(READMES["en"]), self.headings(READMES["fr"]))

    def test_same_external_links(self):
        def ext(p):
            return sorted(t for t in links(p) if t.startswith("http") and "ingevision" not in t)
        self.assertEqual(ext(READMES["en"]), ext(READMES["fr"]))

    def test_language_switch(self):
        self.assertIn("[Français](README.fr.md)", READMES["en"].read_text(encoding="utf-8"))
        self.assertIn("[English](README.md)", READMES["fr"].read_text(encoding="utf-8"))

    def test_each_readme_shows_its_own_language_first(self):
        for lang, path in READMES.items():
            images = [t for t in links(path) if t.startswith("docs/")]
            first = images[0]
            with self.subTest(readme=lang):
                self.assertEqual(first.endswith(".fr.webp"), lang == "fr")


class NoPrivateData(unittest.TestCase):
    PATTERNS = {
        "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
        "local path": re.compile(r"(?:[A-Za-z]:\\|/home/|/Users/)"),
        "ip address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    }

    def test_published_text_has_no_private_data(self):
        files = list(READMES.values()) + list((ROOT / "docs").glob("*.svg"))
        for f in files:
            text = f.read_text(encoding="utf-8")
            for name, pattern in self.PATTERNS.items():
                with self.subTest(file=f.name, kind=name):
                    self.assertEqual(pattern.findall(text), [])


@unittest.skipUnless(os.environ.get("CHECK_EXTERNAL_LINKS"), "set CHECK_EXTERNAL_LINKS=1")
class ExternalLinks(unittest.TestCase):
    # These sites refuse automated clients; their status says nothing about the link.
    SKIP = ("linkedin.com",)

    def test_external_links_are_not_gone(self):
        urls = sorted({t for p in READMES.values() for t in links(p) if t.startswith("http")})
        for url in urls:
            if any(s in url for s in self.SKIP):
                continue
            with self.subTest(url=url):
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 link-check"})
                try:
                    status = urllib.request.urlopen(req, timeout=20).status
                except urllib.error.HTTPError as err:
                    status = err.code
                self.assertNotIn(status, (404, 410))


if __name__ == "__main__":
    unittest.main()
