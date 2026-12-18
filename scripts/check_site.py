"""Check a Hugo build, including relative links in minified HTML."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import subprocess
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.add(attrs[key])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--external", action="store_true")
    args = parser.parse_args()
    root = args.directory
    domain = (root / "CNAME").read_text().strip()
    base = f"https://{domain}/"
    errors = []
    external = set()
    pages = {path: Page(path) for path in root.rglob("*.html")}
    for route in ("", "about", "projects", "writing"):
        if root / route / "index.html" not in pages:
            errors.append(f"Missing page /{route}")
    for path, page in pages.items():
        for link in sorted(page.links):
            url = urlsplit(urljoin(base + path.relative_to(root).as_posix(), link))
            if url.scheme not in ("https", "http"):
                continue
            if url.hostname != domain:
                external.add(url.geturl())
                continue
            target = root / unquote(url.path).lstrip("/")
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.append(f"{path}: missing target {link}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(f"{path}: missing anchor {link}")
    ET.parse(root / "sitemap.xml")
    for feed in ("index.xml", "writing/index.xml"):
        items = ET.parse(root / feed).findall("./channel/item")
        if not items or any(not item.findtext("link") or not item.findtext("title") for item in items):
            errors.append(f"{feed}: empty feed or incomplete item")
    if args.external:
        for link in sorted(external):
            result = subprocess.run(["curl", "-fsSL", "--max-time", "15", "--proto", "=https,http",
                                     "-o", "/dev/null", link])
            if result.returncode:
                errors.append(f"Unable to reach {link}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(pages)} pages, internal links, sitemap and feeds.")
    if args.external:
        print(f"Checked {len(external)} external URLs.")


if __name__ == "__main__":
    main()
