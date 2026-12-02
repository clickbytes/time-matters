"""Compile all versioned Markdown and its supporting files into an offline edition."""

import os
import subprocess
import sys
import tempfile
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from posixpath import dirname, join, normpath
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

import pypandoc


ROOT = Path(__file__).resolve().parents[1]


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        if tag in ("a", "img"):
            target = values.get("href" if tag == "a" else "src")
            if target:
                self.targets.append(target)


def verify_links(archive):
    with ZipFile(archive) as book:
        names = set(book.namelist())
        directories = {dirname(name) for name in names}
        pages = {}
        for name in sorted(names):
            if name.endswith(".html"):
                page = PageLinks()
                page.feed(book.read(name).decode("utf-8"))
                pages[name] = page
        errors = []
        for name, page in pages.items():
            for target in page.targets:
                url = urlsplit(target)
                if url.scheme or url.netloc:
                    continue
                path = normpath(join(dirname(name), unquote(url.path))) if url.path else name
                if path not in names and path not in directories:
                    errors.append(f"{name}: missing {target}")
                elif path in pages and url.fragment and unquote(url.fragment) not in pages[path].ids:
                    errors.append(f"{name}: missing anchor {target}")
        if errors:
            raise SystemExit("\n".join(sorted(set(errors))))


def compile_book():
    subprocess.run([sys.executable, "build.py", "--check"], cwd=ROOT, check=True)
    entries = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    sources = [Path(os.fsdecode(name)) for name in entries.split(b"\0") if name]
    pages = [path for path in sources if path.suffix.lower() == ".md"]
    front = [Path(name) for name in ("README.md", "HYPOTHESIS.md", "manuscript/README.md",
                                      "paper/paper.md", "paper/draft.md", "claims/README.md", "OPEN_QUESTIONS.md")]
    order = front + [path for path in pages if path not in front]
    index = "\n".join(f'<li><a href="{escape(path.with_suffix(".html").as_posix())}">'
                      f'{escape(path.as_posix())}</a></li>' for path in order)
    target = ROOT / "build" / "hrcm-book.zip"
    target.parent.mkdir(exist_ok=True)
    pandoc = pypandoc.get_pandoc_path()
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        archive = Path(temp) / target.name
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as book:
            book.writestr("index.html", '<!doctype html><meta charset="utf-8"><title>HRCM</title>'
                          '<h1>HRCM research record</h1><ol>' + index + '</ol>')
            for path in sources:
                if path.suffix.lower() == ".md":
                    html = subprocess.check_output([
                        pandoc, "--from=markdown+gfm_auto_identifiers+tex_math_single_backslash-yaml_metadata_block",
                        "--to=html5", "--standalone", "--mathml", "--toc", "--fail-if-warnings",
                        "--metadata", f"pagetitle={path.as_posix()}",
                        "--lua-filter=tools/book-links.lua", str(path),
                    ], cwd=ROOT)
                    book.writestr(path.with_suffix(".html").as_posix(), html)
                if path.suffix.lower() == ".md" or not path.parts[0].startswith("."):
                    book.write(ROOT / path, path.as_posix())
        verify_links(archive)
        archive.replace(target)
    print(f"{target}: {len(pages)} Markdown pages")


if __name__ == "__main__":
    compile_book()
