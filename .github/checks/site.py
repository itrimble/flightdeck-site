"""Check the published Pages tree without installing the template toolchain."""
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import struct
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
DOMAIN = "flightdeck.remnantsecurity.com"
PDF = "guide/Flightdeck-Guide.pdf"
BASE = f"https://{DOMAIN}/"
GITHUB_GUIDE = "https://github.com/itrimble/flightdeck-site/blob/main/docs/guide.md"
DATE = re.compile(r"\d{1,2} \w+ \d{4} UTC")
PRIVATE = re.compile(r"(localhost|127\.0\.0\.1|\.ts\.net|/Users/|/home/|\.env\b|PLACEHOLDER)")
PAGES = {BASE: ROOT / "index.html", BASE + "guide/": ROOT / "guide/index.html"}


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.refs = set()
        self.scripts = []
        self.captions = []
        self.title_count = self.videos = 0
        self.capture = None
        self.canonical = None
        self.html = path.read_text(encoding="utf-8")
        self.feed(self.html)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids, a["id"]
            self.ids.add(a["id"])
        if tag == "h1":
            self.title_count += 1
        if tag == "a":
            self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]
        elif tag == "link" and "href" in a:
            self.refs.add(a["href"])
        if tag == "video":
            self.videos += 1
            assert "muted" in a and a.get("aria-label") and "poster" in a
            assert "autoplay" not in a
        if tag == "img":
            assert {"alt", "width", "height"} <= a.keys()
            if "screens/" in a["src"]:
                assert a["alt"]
        if tag == "meta" and a.get("property") == "og:image":
            self.refs.add(a["content"])
        for name in ("src", "poster", "data-src"):
            if a.get(name):
                self.refs.add(a[name])
        if tag == "figcaption":
            self.capture = tag
            self.captions.append("")
        if tag == "script" and "src" not in a:
            assert a.get("type") == "application/ld+json"
            self.capture = tag
            self.scripts.append("")

    def handle_data(self, data):
        if self.capture == "script":
            self.scripts[-1] += data
        elif self.capture == "figcaption":
            self.captions[-1] += data

    def handle_endtag(self, tag):
        if self.capture == tag:
            self.capture = None


def check_guides(pages):
    paths = [ROOT / "README.md", ROOT / "docs/guide.md"]
    sources = {path: path.read_text(encoding="utf-8") for path in paths}
    manual = sources[paths[1]]
    assert "(docs/guide.md)" in sources[paths[0]]
    version = re.search(r"\bFlightdeck (?:preview )?(\d+\.\d+\.\d+)\b", sources[paths[0]])
    assert version, "Keep the preview number in the GitHub overview"
    release = version[1]
    for page in (manual, pages[BASE].html, pages[BASE + "guide/"].html):
        assert re.search(rf"\b{re.escape(release)}\b", page), "The site and both guides must describe the same release"
    assert f"shasum -a 256 Flightdeck-{release}-macOS-arm64.dmg" in manual
    package = re.search(rf"sha256sum -c flightdeck-({re.escape(release)}-\d+)-x86_64\.pkg\.tar\.zst\.sha256", manual)
    assert package and f"sha256sum Flightdeck-{package[1]}-Arch-x86_64.zip" in manual, "Check both Linux downloads"
    digests = re.findall(r"SHA-256\*\*\s+`([0-9a-f]{64})`", manual)
    assert len(digests) == len(set(digests)) == 3, "Include distinct Mac, Linux ZIP and Arch package hashes"
    example = "flightdeck-tui --session 'forge/tmux:%12'"
    assert example in manual
    assert "atlas codex" in manual and "atlas codex" in pages[BASE + "guide/"].html
    assert f"({PDF})" in sources[paths[0]] and f"(../{PDF})" in manual
    assert f"/{PDF}" in pages[BASE + "guide/"].links
    config = json.loads(manual.split("```json\n")[1].split("\n```")[0])
    assert config == json.loads(re.search(r"<code>(\{.*?\})</code>", pages[BASE + "guide/"].html, re.S)[1])
    for page in pages.values():
        assert GITHUB_GUIDE in page.links
        assert example in unescape(page.html)
    for file, source in sources.items():
        assert not PRIVATE.search(source), file
        for link in re.findall(r"\]\(([^()\s]+)\)", source):
            dest = urlsplit(link)
            if dest.scheme == "mailto":
                assert dest.path.endswith("@remnantsecurity.com")
            elif dest.scheme:
                page = pages[dest._replace(fragment="").geturl()]
                assert not dest.fragment or dest.fragment in page.ids, link
            else:
                target = (file.parent / dest.path).resolve() if dest.path else file
                assert target.is_relative_to(ROOT) and target.is_file(), link
                if dest.fragment:
                    headings = re.findall(r"^## (.+)$", sources[target], re.M)
                    assert dest.fragment in {h.lower().replace(" ", "-") for h in headings}, link
        pictures = re.findall(r"^!\[.+?\]\(.+?\)\n\n(\*.*?\*)$", source, re.M)
        assert len(pictures) == source.count("![") > 0
        assert all("Sample sessions" in text and DATE.search(text) for text in pictures)


def check():
    assert (ROOT / "CNAME").read_text().strip() == DOMAIN
    assert (ROOT / ".nojekyll").exists()
    assert f"Sitemap: {BASE}sitemap.xml" in (ROOT / "robots.txt").read_text()
    sitemap = ElementTree.parse(ROOT / "sitemap.xml")
    assert {loc.text for loc in sitemap.findall(".//{*}loc")} == PAGES.keys()
    docs = {url: Document(path) for url, path in PAGES.items()}
    check_guides(docs)
    assets = {"ui.js"}
    for url, doc in docs.items():
        assert doc.canonical == url and doc.title_count == 1
        assert len(doc.captions) == doc.html.count("<figure") > 0
        assert all("Sample sessions" in c and DATE.search(c) for c in doc.captions)
        assert not PRIVATE.search(doc.html)
        for link in doc.links:
            dest = urlsplit(urljoin(url, link))
            if dest.scheme == "mailto":
                assert dest.path.endswith("@remnantsecurity.com")
                continue
            assert dest.scheme == "https"
            if link == GITHUB_GUIDE:
                continue
            if dest.hostname != DOMAIN:
                assert dest.hostname in ("remnantsecurity.com", "apps.remnantsecurity.com")
                continue
            if dest.geturl() == BASE + PDF:
                assets.add(PDF)
                continue
            page = docs[dest._replace(fragment="").geturl()]
            assert not dest.fragment or dest.fragment in page.ids, link
        for raw in doc.refs:
            item = urlsplit(urljoin(url, raw))
            assert item.hostname == DOMAIN and item.scheme == "https", raw
            assets.add(item.path.lstrip("/"))
    for path in sorted(assets):
        file = ROOT / path
        assert file.is_file() and file.stat().st_size and file.resolve().is_relative_to(ROOT), path

    assert PDF in assets
    data = (ROOT / PDF).read_bytes()
    assert len(data) < 2 * 1024**2 and data.startswith(b"%PDF-") and data.rstrip().endswith(b"%%EOF")
    assert len(re.findall(rb"/Type\s*/Page\b", data)) == 4
    assert b"/StructTreeRoot" in data and b"/Marked true" in data
    assert GITHUB_GUIDE.encode() in data and b"mailto:iantrimble@remnantsecurity.com" in data
    assert not re.search(rb"/(?:JavaScript|JS|Launch|EmbeddedFile)\b|(?:localhost|127\.0\.0\.1|file:)/?", data)
    home = docs[BASE]
    schema = json.loads(home.scripts[0])
    assert schema["@type"] == "SoftwareApplication" and schema["url"] == BASE
    assert "offers" not in schema and "In development" in home.html
    assert home.videos == 2 and len(list((ROOT / "screens").glob("*.webp"))) == 10
    assert "font-style: italic" in (ROOT / "flightdeck.css").read_text()
    assert "prefers-reduced-motion" in (ROOT / "ui.js").read_text()
    assert all((ROOT / f"screens/{p.name}").relative_to(ROOT).as_posix() in assets for p in (ROOT / "screens").glob("*.webp"))
    for name in ("phone-list", "phone-codex"):
        key = f"screens/{name}.png"
        assert key in assets
        header = (ROOT / key).read_bytes()[:24]
        assert header[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", header[16:24]) == (390, 844)
    for name in ("reel", "workflow"):
        for ext in ("webm", "mp4"):
            key = f"media/{name}.{ext}"
            assert key in assets and (ROOT / key).stat().st_size <= 3 * 1024**2
            header = (ROOT / key).read_bytes()[:12]
            assert (header[4:8] == b"ftyp" if ext == "mp4" else header[:4] == b"\x1aE\xdf\xa3")
    for name, size in {"favicon": (32, 32), "og-image": (1200, 630), "apple-touch-icon": (180, 180),
                       **{f"icon-{n}": (n, n) for n in (64, 256, 512)}}.items():
        header = (ROOT / f"{name}.png").read_bytes()[:24]
        assert header[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", header[16:24]) == size
    print(f"Validated {len(docs)} pages, {len(assets)} assets, both videos, GitHub documentation and local links.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
