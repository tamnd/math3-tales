#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml==6.0.5"]
# ///
"""The builder and the checks of Math 3.0 Tales.

uv run tools/tales.py check [A1/08 ...]     check every tale and every document, or only the named ones
uv run tools/tales.py figs [A1/08/01 ...]   run the programs that draw the pictures and check the numbers
uv run tools/tales.py build [A1 ...]        make the web edition, the EPUB and the PDF in build/
uv run tools/tales.py plays                 open each web page in Chrome and check that its play starts
uv run tools/tales.py look A1/08 ...        photograph all pictures of a tale on one sheet, build/look/A1-08-01.png
uv run tools/tales.py notes                 write the table of the release notes from build/report.json
uv run tools/tales.py handbook <checkout>   make handbook/*.tsv again from a checkout of math3-handbook
uv run tools/tales.py atlas                 make docs/atlas.md again from world/places.tsv and handbook/volumes.tsv
"""

import argparse
import fcntl
import hashlib
import html
import inspect
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from functools import cache, cached_property
from pathlib import Path

import width
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
BUILD = ROOT / "build"
LANGS = ("en", "vi")
WORKERS = min(4, os.cpu_count() or 2)
WORDS = {
    "en": dict(chapter="Chapter", tale="tale", workshop="the workshop", aloud="To read aloud", contents="Contents", next="Next tale",
               prev="Tale before", web="Open the play in the web edition.", version="Version"),
    "vi": dict(chapter="Chương", tale="truyện", workshop="xưởng thực hành", aloud="Người lớn đọc cho bé nghe", contents="Mục lục", next="Truyện tiếp theo",
               prev="Truyện trước", web="Mở trò chơi trong bản web.", version="Phiên bản"),
}


# ---------------------------------------------------------------- content


class UniqueLoader(yaml.SafeLoader):
    """A YAML loader that refuses a key that comes twice."""


def _mapping(loader, node):
    keys = [loader.construct_object(k) for k, _ in node.value]
    if twice := {k for k in keys if keys.count(k) > 1}:
        raise yaml.YAMLError(f"the key comes twice: {', '.join(map(str, twice))}")
    return yaml.SafeLoader.construct_mapping(loader, node, deep=True)


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


def load(path):
    return yaml.load(path.read_text(encoding="utf-8"), UniqueLoader) or {}  # noqa: S506, a subclass of SafeLoader


def front_matter(text):
    if m := re.match(r"---\n(.*?)\n---\n", text, re.S):
        return yaml.load(m[1], UniqueLoader) or {}, text[m.end() :]  # noqa: S506
    return {}, text


@dataclass
class Tale:
    chapter: "Chapter"
    path: Path

    @property
    def number(self):
        return int(self.path.name[:2])

    @property
    def id(self):
        return f"{self.chapter.volume.code}/{self.chapter.path.name[:2]}/{self.path.name[:2]}"

    @property
    def page(self):
        return f"{self.chapter.path.name[:2]}-{self.path.name[:2]}.html"

    def source(self, lang):
        return self.path / f"{lang}.md"

    def text(self, lang):
        return front_matter(self.source(lang).read_text(encoding="utf-8"))

    def title(self, lang):
        return self.text(lang)[0]["title"]

    @property
    def form(self):
        """1 is the form of the first drafts. 2 is the form of docs/writing.md. The books can have both until the rewrite is done."""
        return self.text("en")[0].get("form", 1) if self.source("en").exists() else 1

    @property
    def workshop(self):
        """The last page of a chapter, with the laboratory and the puzzles. No section of the handbook belongs to it."""
        return self.path.name.endswith("-workshop")


@dataclass
class Chapter:
    volume: "Volume"
    path: Path

    @cached_property
    def meta(self):
        return load(self.path / "chapter.yaml")

    @property
    def number(self):
        return int(self.path.name[:2])

    @cached_property
    def tales(self):
        return [Tale(self, p) for p in sorted(self.path.glob("[0-9][0-9]-*")) if p.is_dir()]


@dataclass
class Volume:
    path: Path
    meta: dict = field(default_factory=dict)

    def __post_init__(self):
        self.meta = load(self.path / "volume.yaml")

    @property
    def code(self):
        return self.path.name.split("-")[0]

    @property
    def level(self):
        return self.meta["level"]

    def file(self, lang, ext):
        return f"{self.code}-{self.meta['slug']}{'' if lang == 'en' else '-' + lang}.{ext}"

    @cached_property
    def chapters(self):
        return [Chapter(self, p) for p in sorted(self.path.glob("[0-9][0-9]-*")) if p.is_dir()]

    @cached_property
    def tales(self):
        return [t for c in self.chapters for t in c.tales]

    @property
    def workshops(self):
        return sum(t.workshop for t in self.tales)


def series():
    return load(CONTENT / "series.yaml")


def volumes(codes=()):
    found = {p.name.split("-")[0]: p for p in CONTENT.iterdir() if (p / "volume.yaml").exists()}
    listed = series()["volumes"]
    if set(found) != set(listed):
        sys.exit(f"tales: content/series.yaml lists {sorted(listed)}, and content/ has {sorted(found)}")
    # a volume that has its text but no tale yet is not a book
    return [Volume(found[c]) for c in listed if (not codes or c in codes) and any(found[c].glob("*/*/en.md"))]


def chosen(tale, names):
    """Is the tale named? "A1" is a volume, "A1/09" is a chapter, "A1/09/02" and "A1/09-02" are one tale. No name is all tales."""
    starts = [n.upper().replace("-", "/") + ("" if "/" in n else "/") for n in names]
    return not starts or tale.id.startswith(tuple(starts))


def handbook():
    """The sections of the handbook: (volume, chapter slug, section slug) -> (level, title)."""
    rows = [r.split("\t") for r in (ROOT / "handbook/sections.tsv").read_text(encoding="utf-8").splitlines()]
    return {(r[0], r[4], r[6]): (r[2], r[7]) for r in rows}


# ---------------------------------------------------------------- check


class Faults:
    def __init__(self):
        self.items = []

    def add(self, path, line, text):
        self.items.append(f"{path.relative_to(ROOT)}:{line}: {text}")


def prose(line):
    """The line without mathematics, code, links and attributes, for the check of words."""
    line = re.sub(r"\$\$.*?\$\$|\$[^$]+\$|`[^`]*`", " ", line)
    return re.sub(r"\]\([^)]*\)|<[^>]*>|https?://\S+", "] ", line)


@cache
def banned(kind):
    return [(re.compile(rf"(?<!\w){re.escape(e['phrase'])}(?!\w)", re.I), e)
            for e in load(ROOT / "style/banned.yaml")["entries"] if e["where"] in ("all", kind)]


@cache
def site_words():
    """One pattern for the English words that the check of math3.tamnd.com refuses on a Vietnamese page, matched as that check does."""
    phrases = [r"[\s-]+".join(map(re.escape, re.split(r"[\s-]+", p))) for p in load(ROOT / "style/banned.yaml")["site"]]
    pattern = re.compile(rf"(?<![\w'\u2019-])(?:{'|'.join(phrases)})(?![\w'\u2019-])", re.I)
    return [(pattern, {"use": "the check of the site refuses this English word on a Vietnamese page, so write it in Vietnamese"})]


@cache
def maths_commands():
    """The commands that work in the PDF and in the web edition."""
    lines = (ROOT / "style/maths.txt").read_text(encoding="utf-8").split("\n")
    return {name for line in lines if not line.startswith("#") for name in line.split()}


def check_maths(path, faults):
    """One command that LaTeX does not know stops the PDF of the whole book, so it must not get into main."""
    for n, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        for name in re.findall(r"(?<!\\)(?:\\\\)*\\([A-Za-z]+)", line):
            if name not in maths_commands():
                faults.add(path, n, f"the maths command '\\{name}' is not in style/maths.txt: use one that is, or test it in the PDF and on the web and add it")
        if re.search(r"\\[bB]igg?[lr]?\s*/", line):
            faults.add(path, n, "a large slash makes the EPUB invalid: write a fraction or a plain slash")
    for n, points, limit in width.displays(path.read_text(encoding="utf-8")):
        if points > limit:
            faults.add(path, n, "this formula is probably too wide for the page of the PDF: split it with aligned or gathered")


def check_code(path, faults):
    """The code font of the PDF has some of the Vietnamese letters and not others, and one missing letter stops the book."""
    code = False
    for n, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        if line.startswith("```"):
            code = not code
        elif letters := "".join(sorted(set(re.findall("[\u0100-\u024f\u1e00-\u1eff]", line if code else "".join(re.findall(r"`[^`]+`", line)))))):
            faults.add(path, n, f"the letters {letters} stand in code, and the code font of the PDF may not have them: write these words outside of the code")
            continue
        if signs := "".join(sorted(set(re.findall("[⁎∡⟶⥤⦃⦄]", line if code else "".join(re.findall(r"`[^`]+`", line)))))):
            faults.add(path, n, f"no font of the PDF has the signs {signs}, which stand in code: write the line without them, or add them to tex/tales.sty")


def heading_id(text):
    """The id that pandoc gives to a heading: its own {#id}, or its text in lower case with hyphens."""
    if own := re.search(r"\{[^}]*#([^\s}]+)[^}]*\}\s*$", text):
        return own[1]
    text = re.sub(r"\s*\{[^}]*\}\s*$", "", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[^\w\s.-]", "", re.sub(r"(?<!\w)_|_(?!\w)", "", text)).lower()
    return re.sub(r"^[\W\d_]+", "", re.sub(r"\s+", "-", text.strip())) or "section"


# scripts that Libertinus does not have, such as Chinese: one such sign stops the PDF and so the whole release
FOREIGN = re.compile(r"[\u0530-\u1dff\u2e80-\uffef\U00010000-\U0001d3ff\U0001f000-\U0003ffff]")


def check_text(path, lang, kind, faults):
    """The marks, the words and the shape of the paragraphs."""
    lines = path.read_text(encoding="utf-8").split("\n")
    words = banned(kind) if lang == "en" else site_words()
    code = math = head = False
    before = ""
    for n, line in enumerate(lines, 1):
        if path.name in ("en.md", "vi.md") and (m := FOREIGN.search(line)):
            faults.add(path, n, f"the fonts of the books have no '{m[0]}' (U+{ord(m[0]):04X}): write the word in Latin letters")
        if n == 1 and line == "---":
            head = True
            continue
        if head:
            head = line != "---"
            if lang == "vi" and (m := site_words()[0][0].search(line)):
                faults.add(path, n, f"the word '{m[0]}': {site_words()[0][1]['use']}")
            continue
        for mark, name in (("\u2014", "an em dash"), ("\u2013", "an en dash"), ("\u2026", "an ellipsis character")):
            if mark in line:
                faults.add(path, n, f"{name}: use a comma, a colon, a full stop or brackets")
        if line.startswith("```"):
            code = not code
            before = ""
            continue
        if code:
            continue
        if line != line.rstrip():
            faults.add(path, n, "a space at the end of the line")
        if "\t" in line:
            faults.add(path, n, "a tab")
        if line.count("$$") == 1:
            math = not math
            before = ""
            continue
        if math:
            continue
        if m := re.search(r"(?<!\\)</?[A-Za-z][\w-]*(?:\s[^<>]*)?/?>", re.sub(r"`[^`]*`|(?<!\\)\$[^$]*\$", "", line)):
            faults.add(path, n, f"'{m[0]}' is an HTML tag for pandoc and can make the EPUB invalid: write \\< and \\> for the signs themselves")
        clean = prose(line)
        for pattern, entry in words:
            text = clean
            for phrase in entry.get("allow", []):
                text = text.replace(phrase, " ")
            if m := pattern.search(text):
                faults.add(path, n, f"the word '{m[0]}': {entry['use']}")
        plain = line and not re.match(r"\s*([-*+] |\d+\. |\||>|:::|#|!\[|<|---$)", line)
        item = re.match(r"\s*([-*+] |\d+\. )", before)
        if plain and before and (plain_line(before) or item):
            faults.add(path, n, "a line break inside a paragraph: write one paragraph on one line")
        before = line
    if math or code:
        faults.add(path, len(lines), "a block of mathematics or code has no end")


def plain_line(line):
    return bool(line) and not re.match(r"\s*([-*+] |\d+\. |\||>|:::|#|!\[|<|---$)", line)


HEADS = {
    "en": dict(bend="Where the story is not quite true", landing="On the landing", truth="The mathematical secret",
               puzzles="Puzzles", rule="*Everything on a card is true. Everything else is a tale.*", source="*Source:"),
    "vi": dict(bend="Chỗ câu chuyện nói chưa thật", landing="Trên bến tàu", truth="Bí mật toán học",
               puzzles="Câu đố", rule="*Điều gì viết trên thẻ đều có thật. Còn lại là truyện.*", source="*Nguồn:"),
}
# The fixed headings of form 2, in their order. The story comes before the first one, with its own headings.
PARTS = {
    "tale": {
        "en": ("The road so far", "The mathematical secret", "Alice's notebook", "Think about it", "History notes"),
        "vi": ("Con đường đã đi", "Bí mật toán học", "Sổ tay của Alice", "Thử nghĩ xem", "Ghi chú lịch sử"),
    },
    # the tales of S1 to S8, for a child and an adult who reads aloud: docs/young.md
    "young": {
        "en": ("Now you", "The mathematical secret", "Think about it", "For the grown-up", "History notes"),
        "vi": ("Đến lượt em", "Bí mật toán học", "Thử nghĩ xem", "Dành cho người lớn", "Ghi chú lịch sử"),
    },
    "workshop": {
        "en": ("The laboratory", "Puzzles", "The notebook of the chapter", "The next door"),
        "vi": ("Phòng thí nghiệm", "Câu đố", "Sổ tay của cả chương", "Cánh cửa tiếp theo"),
    },
}
OLD_BLOCKS = ("riddle", "sofar", "links", "card")
PICTURES = {"tale": (6, 12), "young": (4, 9)}
TABLES = {"tale": 2, "young": 0}
STORY = {"young": 900}  # the most words of a story that is read aloud
SPEECH = 8  # the most pieces of speech in a story: a story describes and shows, and talks little


def page_kind(tale):
    """Which fixed parts the page has."""
    return "workshop" if tale.workshop else "young" if tale.chapter.volume.level == "elementary" else "tale"


def blocks(body, name):
    return re.findall(rf"^::: (?:{name}|\{{\.{name}[^}}]*\}})\n(.*?)^:::$", body, re.S | re.M)


def images(body):
    return re.findall(r"!\[[^\]]*\]\(([^)]+)\)", body)


def shape(body):
    """What the two languages must have in common."""
    return {
        # a picture of form 2 has one file for each language: 01-en.svg and 01-vi.svg
        "pictures": [re.sub(r"-(?:en|vi)\.svg$", ".svg", name) for name in images(body)],
        "blocks": re.findall(r"^::: \{?\.?(\w+)", body, re.M),
        "headings": len(re.findall(r"^## ", body, re.M)),
        "displays": len(re.findall(r"\$\$.+?\$\$", body, re.S)),
        "tables": len(re.findall(r"^\|[-| :]+\|$", body, re.M)),
    }


def check_form2(tale, lang, body, faults):
    """The parts of a tale or a workshop as docs/writing.md describes them."""
    path = tale.source(lang)
    sort = page_kind(tale)
    heads = PARTS[sort][lang]

    def fault(text):
        faults.add(path, 1, text)

    if re.match(r"\d+\.\d+", str(tale.title(lang))):
        fault("the title has a number: the books and the site add it")
    found = [h for h in re.findall(r"^## (.+)$", body, re.M) if h in heads]
    if found != list(heads):
        fault(f"the fixed headings are {found}, and they must be {list(heads)}")
        return
    if old := [name for name in OLD_BLOCKS if blocks(body, name)]:
        fault(f"a block of the old form: {', '.join(old)}")
    verses, pictures = blocks(body, "verse"), images(body)
    if not 1 <= len(verses) <= 3:
        fault(f"{len(verses)} verses: a page has one or two, and at most three")
    if any(not re.search(r"^\*\*.+\*\*$", verse, re.M) for verse in verses):
        fault("a verse has no title: its first line is **The title**")
    if any(re.search(r"^\|.*\n\n+\|", verse, re.M) for verse in verses):
        fault("two stanzas with an empty line between them: write a line with only | there, or the gap is lost")
    if not blocks(body, "answers"):
        fault("a block 'answers' is missing")
    for image in pictures:
        if (m := re.search(r"-(en|vi)\.svg$", image)) and m[1] != lang:
            fault(f"the picture {image} is for the other language")
    if tale.workshop:
        if not blocks(body, "play"):
            fault("a block 'play' is missing")
        return
    before, history = body.split(f"\n## {heads[1]}\n")[0], body.split(f"\n## {heads[-1]}\n")[1]
    least, most = PICTURES[sort]
    if not least <= len(pictures) <= most:
        fault(f"{len(pictures)} pictures: a tale has {least} to {most}")
    if (tables := shape(before)["tables"]) < TABLES[sort]:
        fault(f"{tables} tables before the mathematical secret: a tale has {TABLES[sort]} or more")
    story = "\n".join(line for line in before.split("\n") if not line.startswith("|"))
    words = len(re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body.split(f"\n## {heads[0]}\n")[0]).split())
    if words > STORY.get(sort, words) * (1.4 if lang == "vi" else 1):  # a Vietnamese word of two syllables counts twice
        fault(f"{words} words of story: {STORY[sort]} are the most for a child who listens")
    speech = [q for q in re.findall(r'["\u201c]([^"\u201c\u201d\n]+)["\u201d]', story) if len(q.split()) >= 4]
    if len(speech) > SPEECH:
        fault(f"{len(speech)} pieces of speech, and {SPEECH} are the most: tell it, or show it in a picture or a table")
    sources = [line for line in history.split("\n") if line.startswith(HEADS[lang]["source"])]
    if not sources:
        fault("the history notes have no line with a source")
    if any("wikipedia" in line.lower() for line in sources):
        fault("Wikipedia is not the source of a note, open a real source")


def check_quote(path, meta, faults):
    """The quotation under the title: one or two short sentences of somebody in the tales, and who says them."""
    quote, by = str(meta.get("quote") or ""), str(meta.get("by") or "")
    if not quote or not by:
        faults.add(path, 1, "the front matter needs 'quote' and 'by': the quotation under the title")
    if len(quote) > 170 or len(by) > 70:
        faults.add(path, 1, f"the quotation is too long: {len(quote)} letters of 170, and {len(by)} of 70 for the name")
    if quote and re.search(r'["\u201c\u201d|\n]|^[#>*-]', quote + by):
        faults.add(path, 1, "the quotation has no quotation marks and no signs of Markdown: the books add the marks")


def check_tale(tale, level, first, faults):
    shapes, form, seen = {}, tale.form, set()
    for lang in LANGS:
        path = tale.source(lang)
        if not path.exists():
            faults.add(path, 1, "the file is missing: each tale is in English and in Vietnamese")
            continue
        meta, body = tale.text(lang)
        if not meta.get("title"):
            faults.add(path, 1, "the front matter has no title")
        check_text(path, lang, "tales", faults)
        check_maths(path, faults)
        check_code(path, faults)
        shapes[lang] = shape(body)
        if len(re.findall(r"^:::+ *\S", body, re.M)) != len(re.findall(r"^:::+$", body, re.M)):
            faults.add(path, 1, "a block ':::' has no end, or an end too many")
        seen.update(images(body))
        need = {"verse": 1, "card": 1, "play": 1, "links": 1} if form == 1 else {}
        if meta.get("form", 1) != form:
            faults.add(path, 1, "the two languages do not have the same form")
        if form == 2:
            check_quote(path, meta, faults)
            check_form2(tale, lang, body, faults)
        elif level != "elementary":
            need |= {"sofar": 1, "answers": 1}
            for key in ("truth", "puzzles", "bend", "landing"):
                if f"\n## {HEADS[lang][key]}\n" not in body:
                    faults.add(path, 1, f"the part '{HEADS[lang][key]}' is missing")
            if HEADS[lang]["rule"] not in body:
                faults.add(path, 1, f"the line '{HEADS[lang]['rule']}' is missing")
        if first and form == 1 and level != "elementary":
            need["riddle"] = 1
        for name, least in need.items():
            if len(blocks(body, name)) < least:
                faults.add(path, 1, f"a block '{name}' is missing")
        for card in blocks(body, "card"):
            if HEADS[lang]["source"] not in card:
                faults.add(path, 1, f"a card has no source: {card.strip().splitlines()[0]}")
            if any(HEADS[lang]["source"] in line and "wikipedia" in line.lower() for line in card.splitlines()):
                faults.add(path, 1, f"Wikipedia is not the source of a card, open a real source: {card.strip().splitlines()[0]}")
        for name in ("verse", "riddle"):
            for block in blocks(body, name):
                if not re.search(r"^\| ", block, re.M):
                    faults.add(path, 1, f"the block '{name}' has no lines that start with '| '")
        for image in images(body):
            if not (tale.path / image).exists():
                faults.add(path, 1, f"the picture {image} is missing")
        titles = re.findall(r"^#+ +(.+)$", re.sub(r"^```.*?^```$", "", body, flags=re.S | re.M), re.M)
        ids = {heading_id(title): title for title in titles}
        for play in re.findall(r"^::: \{\.play #([\w-]+)\}", body, re.M):
            if play in ids:
                faults.add(path, 1, f"the play '{play}' has the id of the heading '{ids[play]}': give the play a name of two words")
            source = tale.path / "play.js"
            if not source.exists() or f"Tales.start('{play}'" not in source.read_text(encoding="utf-8"):
                faults.add(path, 1, f"play.js does not start the play '{play}'")
    if len(shapes) == 2:
        for key, value in shapes["en"].items():
            if value != shapes["vi"][key]:
                faults.add(tale.source("vi"), 1, f"{key} differ: English has {value}, Vietnamese has {shapes['vi'][key]}")
        for svg in tale.path.glob("figs/*.svg"):
            if f"figs/{svg.name}" not in seen:
                faults.add(svg, 1, "no tale uses this picture")
    counts_only = tale.chapter.volume.code in ("S1", "S2")  # there the numbers are counts, and figs.py checks them
    for name in ("figs.py",) + (() if counts_only or form == 1 else ("sums.py",)):
        if not (tale.path / name).exists():
            faults.add(tale.path / name, 1, "the file is missing")


def check(args):
    faults = Faults()
    sections = handbook()
    names = {(v, c) for v, c, _ in sections}
    count, folders = 0, []
    for volume in volumes():
        if not any(chosen(t, args.names) for t in volume.tales):
            continue
        folders.append(volume.path)
        yml = volume.path / "volume.yaml"
        for key in ("title", "slug", "level", "handbook", "about"):
            if key not in volume.meta:
                faults.add(yml, 1, f"the key '{key}' is missing")
        for chapter in volume.chapters:
            tales = [t for t in chapter.tales if chosen(t, args.names)]
            if args.names and not tales:
                continue
            folders.append(chapter.path)
            if (volume.code, chapter.path.name) not in names:
                faults.add(chapter.path / "chapter.yaml", 1, "the handbook has no chapter with this name")
            if set(chapter.meta.get("title", {})) != set(LANGS):
                faults.add(chapter.path / "chapter.yaml", 1, "the title must be in English and in Vietnamese")
            for tale in tales:
                count += 1
                folders.append(tale.path)
                section = sections.get((volume.code, chapter.path.name, tale.path.name))
                if tale.workshop:
                    if tale.number != sum(k[:2] == (volume.code, chapter.path.name) for k in sections) + 1:
                        faults.add(tale.path / "en.md", 1, "the workshop has the number after the last section of the chapter")
                elif section is None:
                    faults.add(tale.path / "en.md", 1, "the handbook has no section with this name")
                elif section[0] != volume.level:
                    faults.add(yml, 1, f"the level is {volume.level}, and the handbook says {section[0]}")
                check_tale(tale, volume.level, tale.number == 1, faults)
    documents = [p for p in ROOT.glob("*.md")] + [p for d in ("docs", ".github", "content/front") for p in (ROOT / d).rglob("*.md")]
    documents += [*CONTENT.glob("*/plan.md"), *CONTENT.glob("*/*/plan.md")]
    scripts = [ROOT / "web/tales.js", *CONTENT.rglob("play.js")]
    if args.names:
        documents = [p for p in documents if p.parent in folders]
        scripts = [p for p in scripts if p.parent in folders]
    for path in sorted(documents):
        check_text(path, "vi" if path.name == "vi.md" else "en", "docs", faults)
        for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)#\s]+)", re.sub(r"^```.*?^```$", "", path.read_text(encoding="utf-8"), flags=re.S | re.M)):
            if not (path.parent / link).exists():
                faults.add(path, 1, f"the link {link} goes nowhere")
    page = ROOT / "docs/atlas.md"
    if not page.exists() or page.read_text(encoding="utf-8") != atlas_text():
        faults.add(page, 1, "the page is out of date: run 'uv run tools/tales.py atlas'")

    def parse(script):
        return script, subprocess.run(["node", "--check", script], capture_output=True, text=True, check=False)

    with ThreadPoolExecutor(WORKERS) as pool:
        for script, run in pool.map(parse, scripts):
            if run.returncode:
                faults.add(script, 1, run.stderr.strip().splitlines()[0])
    print("\n".join(sorted(faults.items)))
    print(f"tales check: {count} tales, {len(documents)} documents, {len(faults.items)} faults")
    return bool(faults.items) or (bool(args.names) and not count)


# ---------------------------------------------------------------- pictures and numbers


def same_picture(old, new):
    """Two computers can round the last digit of a coordinate in two ways. Such a picture is the same picture."""
    number = rb"-?\d+\.?\d*"
    words = rb">[^<]*<"
    if old is None or re.findall(words, old) != re.findall(words, new) or re.sub(number, b"0", old) != re.sub(number, b"0", new):
        return False
    return all(abs(float(a) - float(b)) < 0.11 for a, b in zip(re.findall(number, old), re.findall(number, new), strict=True))


def figs(args):
    tales = [t for v in volumes() for t in v.tales if chosen(t, args.names)]
    env = os.environ | {"PYTHONPATH": str(ROOT / "figs"), "PYTHONDONTWRITEBYTECODE": "1"}
    programs = [t.path / n for t in tales for n in ("figs.py", "sums.py") if (t.path / n).exists()]
    if not args.names:
        programs.append(ROOT / "figs/covers.py")

    def pictures():
        return {p: p.read_bytes() for d in (CONTENT, ROOT / "figs") for p in d.rglob("*.svg")}

    def run(program):
        return program, subprocess.run([sys.executable, program], cwd=program.parent, env=env, capture_output=True, text=True, check=False)

    bad, old = 0, pictures()
    with ThreadPoolExecutor(WORKERS) as pool:
        for program, result in pool.map(run, programs):
            if result.returncode:
                bad += 1
                print(f"{program.relative_to(ROOT)}: failed\n{result.stderr}")
    changed = []
    for path, data in sorted(pictures().items()):
        if old.get(path) == data:
            continue
        if args.check and same_picture(old.get(path), data):
            path.write_bytes(old[path])
        else:
            changed.append(path)
    for path in changed:
        print(f"{path.relative_to(ROOT)}: drawn again")
    print(f"tales figs: {len(programs)} programs, {bad} failed, {len(changed)} pictures changed")
    return bool(bad) or (args.check and bool(changed))


# ---------------------------------------------------------------- build


def tool(*args, stdin=None, cwd=ROOT):
    result = subprocess.run([str(a) for a in args], input=stdin, cwd=cwd, capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(f"{args[0]} failed:\n{(result.stderr or result.stdout)[-4000:]}")
    if args[0] == "pandoc" and result.stderr.strip():
        print(result.stderr.strip(), file=sys.stderr)
    return result.stdout


def kicker(tale, lang):
    w, v = WORDS[lang], tale.chapter.volume
    here = w["workshop"] if tale.workshop else f"{w['tale']} {tale.number}"
    parts = [v.code, v.meta["title"][lang], f"{w['chapter']} {tale.chapter.number}, {here}"]
    if v.level == "elementary":
        parts.append(w["aloud"])
    return " · ".join(parts)


def place(tale, lang):
    return f"{tale.chapter.number}.{tale.number} {tale.title(lang)}"


# The names of the parts in the style files, in the order of PARTS.
PART_CLASSES = {"tale": ("road", "secret", "notebook", "think", "history"), "young": ("turn", "secret", "think", "grownup", "history"),
                "workshop": ("laboratory", "puzzles", "notebook", "door")}
SOURCE = re.compile(r"^\*((?:Sources?|Nguồn)\b[^\n]*)\*$", re.M)
ANSWERS = re.compile(r"^(::: \{\.answers\}\n)(\*\*[^*\n]+?)\.?\*\*\s+(1\. [^\n]+)(?=\n)", re.M)


def answer_list(m):
    """Answers in one paragraph, "1. Yes. 2. No.", become a list. If the numbers are not clear, the paragraph stays as it is."""
    items, rest, n = [], m[3], 1
    while len(cut := re.split(rf"(?:(?<=[.?!:)”\"$*]) |^){n}\. (?=\S)", rest)) == 2:
        items.append(cut[0])
        rest, n = cut[1], n + 1
    if n < 3 or len(cut) > 2:
        return m[0]
    items.append(rest)
    return f"{m[1]}{m[2]}**\n\n" + "\n".join(f"{i}. {item.strip()}" for i, item in enumerate(items[1:], 1))


def dress(tale, lang):
    """The text of a tale, with a block around each fixed part, each source and each answer, so that the style files can show them."""
    meta, body = tale.text(lang)
    if tale.form == 1:
        return body
    if quote := meta.get("quote"):
        body = f"::: {{.motto}}\n{quote}\n\n{meta.get('by', '')}\n:::\n\n{body.lstrip()}"
    sort = page_kind(tale)
    names = dict(zip(PARTS[sort][lang], PART_CLASSES[sort], strict=True))
    out, opened = [], False
    for piece in re.split(r"^(?=## )", body, flags=re.M):
        name = names.get(piece.split("\n", 1)[0][3:].strip())
        if opened:
            out.append("::::::\n\n")
        out.append(f"\n\n:::::: {{.part .{name}}}\n{piece.rstrip()}\n\n" if name else piece)
        opened = bool(name)
    body = "".join(out) + ("::::::\n" if opened else "")
    body = ANSWERS.sub(answer_list, body)
    body = re.sub(r"^(::: \{\.answers\}\n\*\*[^*\n]+?)\.\*\*(?=\n\n)", r"\1**", body, flags=re.M)
    return SOURCE.sub(r"::: {.source}\n\1\n:::", body)


def whole_numbers(text):
    """Keep a number with a decimal comma in one piece: MathML puts a space after a comma that stands alone."""
    return re.sub(r"(\d+)\{,\}(\d+)", r"\\text{\1,\2}", text)


def build_web(vols, version):
    out = BUILD / "web"
    shutil.rmtree(out, ignore_errors=True)
    (out / "kit").mkdir(parents=True)
    for name in ("tales.css", "tales.js"):
        shutil.copy(ROOT / "web" / name, out / "kit" / name)
    jobs = []
    for volume in vols:
        for i, tale in enumerate(volume.tales):
            for lang in LANGS:
                around = (volume.tales[i - 1] if i else None, volume.tales[i + 1] if i + 1 < len(volume.tales) else None)
                jobs.append((tale, lang, around))
            shutil.copytree(tale.path / "figs", out / volume.code / tale.page[:-5] / "figs")
            if (tale.path / "play.js").exists():
                shutil.copy(tale.path / "play.js", out / volume.code / tale.page[:-5] / "play.js")

    def page(job):
        tale, lang, (before, after) = job
        w, folder = WORDS[lang], tale.page[:-5]
        body = dress(tale, lang).replace("](figs/", f"](../../{tale.chapter.volume.code}/{folder}/figs/")
        target = out / lang / tale.chapter.volume.code / tale.page
        target.parent.mkdir(parents=True, exist_ok=True)
        var = {"kicker": kicker(tale, lang), "level": tale.chapter.volume.level, "contents": w["contents"], "code": tale.chapter.volume.code,
               "folder": folder, "page": tale.page, "accent": tale.chapter.volume.meta["colour"], "other": "vi" if lang == "en" else "en",
               "other-name": "Tiếng Việt" if lang == "en" else "English"}
        if (tale.path / "play.js").exists():
            var["play"] = "1"
        if before:
            var |= {"prev": before.page, "prev-title": place(before, lang)}
        if after:
            var |= {"next": after.page, "next-title": place(after, lang)}
        extra = [x for k, v in var.items() for x in ("--variable", f"{k}={v}")]
        tool("pandoc", "--from", "markdown", "--to", "html5", "--math-method=mathml", "--template", ROOT / "web/page.html",
             "--metadata", f"pagetitle={tale.title(lang)}", "--metadata", f"title={tale.title(lang)}", "--metadata", f"lang={lang}",
             *extra, "--output", target, stdin=whole_numbers(body))
        # a browser can put a full stop after a formula on the next line, so the formula and the sign stay together
        text = target.read_text(encoding="utf-8")
        text = re.sub(r"(<math [^>]*display=\"inline\"(?:(?!</math>).)*</math>)([.,;:!?)”’]+)", r'<span class="keep">\1\2</span>', text, flags=re.S)
        target.write_text(text, encoding="utf-8")

    with ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(page, jobs))
    for lang in LANGS:
        w, s, rows = WORDS[lang], series(), []
        for v in vols:
            rows.append(f'<section><h2>{v.code} · {html.escape(v.meta["title"][lang])}</h2><p>{html.escape(v.meta["about"][lang])}</p>')
            for c in v.chapters:
                items = "".join(f'<li><a href="{v.code}/{t.page}">{html.escape(place(t, lang))}</a></li>' for t in c.tales)
                rows.append(f"<h3>{w['chapter']} {c.number}. {html.escape(c.meta['title'][lang])}</h3><ul>{items}</ul>")
            rows.append("</section>")
        body = tool("pandoc", "--from", "markdown", "--to", "html5", stdin=front_matter((CONTENT / f"front/{lang}.md").read_text(encoding="utf-8"))[1])
        other = "vi" if lang == "en" else "en"
        text = (ROOT / "web/index.html").read_text(encoding="utf-8")
        for key, value in {"lang": lang, "title": s["title"][lang], "front": body, "rows": "".join(rows), "other": other,
                           "other-name": "Tiếng Việt" if lang == "en" else "English", "version": f"{w['version']} {version}"}.items():
            text = text.replace("{{" + key + "}}", value)
        (out / lang / "index.html").write_text(text, encoding="utf-8")
    (out / "index.html").write_text((ROOT / "web/start.html").read_text(encoding="utf-8"), encoding="utf-8")
    (out / "covers").mkdir()
    for volume in vols:
        for lang in LANGS:
            shutil.copy(cover(volume, lang, "svg"), out / "covers")
    (out / "tales.json").write_text(json.dumps(tales_list(vols, version), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"web: {len(jobs)} pages")


def tales_list(vols, version):
    """The list of the volumes, chapters and tales for other programs, for example the site math3.tamnd.com."""
    def both(make):
        return {lang: make(lang) for lang in LANGS}

    def one(t):
        return {"number": t.number, "page": t.page, "title": both(t.title), "play": (t.path / "play.js").exists()}

    return {"format": 1, "version": version, "title": series()["title"], "volumes": [
        {"code": v.code, "title": v.meta["title"], "about": v.meta["about"], "level": v.level, "handbook": v.meta["handbook"], "colour": v.meta["colour"],
         "sections": sum(k[0] == v.code for k in handbook()) + v.workshops, "cover": both(lambda lang: f"covers/{v.code}-{lang}.svg"),
         "files": both(lambda lang: {ext: v.file(lang, ext) for ext in ("pdf", "epub")}),
         "chapters": [{"number": c.number, "title": c.meta["title"], "tales": [one(t) for t in c.tales]} for c in v.chapters if c.tales]}
        for v in vols]}


def assemble(volume, lang, pictures):
    """The whole volume as one Markdown text: a chapter is a heading 1, a tale is a heading 2."""
    w = WORDS[lang]
    front = volume.meta.get("front", "read-aloud" if volume.level == "elementary" else "")
    parts = [front_matter((CONTENT / "front" / front / f"{lang}.md").read_text(encoding="utf-8"))[1]]
    for chapter in volume.chapters:
        parts.append(f"# {w['chapter']} {chapter.number}. {chapter.meta['title'][lang]}\n")
        for tale in chapter.tales:
            body = dress(tale, lang)
            body = re.sub(r"^(#+ )", r"#\1", body, flags=re.M)
            body = re.sub(r"\]\(figs/([^)]+)\)", lambda m, t=tale: f"]({pictures(t, m[1])})", body)
            parts.append(f"## {place(tale, lang)} {{#{tale.id.replace('/', '-')}}}\n\n{body}")
    return "\n\n".join(parts)


def cover(volume, lang, ext):
    target = BUILD / "covers" / f"{volume.code}-{lang}.{ext}"
    target.parent.mkdir(parents=True, exist_ok=True)
    source = ROOT / "figs/covers" / f"{volume.code}-{lang}.svg"
    size = ["--width", "1400"] if ext == "png" else []
    tool("rsvg-convert", "--format", ext, *size, "--output", target, source)
    return target


def metadata(volume, lang, version):
    s = series()
    return ["--metadata", f"title={volume.meta['title'][lang]}", "--metadata", f"lang={lang}", "--metadata", f"author={s['author']}",
            "--metadata", f"rights={s['license']}", "--metadata", f"subtitle={volume.code} · {s['title'][lang]}",
            "--variable", f"version={version}", "--variable", f"contents={WORDS[lang]['contents']}",
            "--variable", f"version-word={WORDS[lang]['version']}", "--variable", f"accent={volume.meta['colour'][1:].upper()}",
            *(["--variable", "large=1"] if volume.level == "elementary" else [])]


def build_epub(volume, lang, version):
    target = BUILD / volume.file(lang, "epub")
    text = assemble(volume, lang, lambda t, name: (t.path / "figs" / name).relative_to(ROOT))
    style = BUILD / "epub" / f"{volume.code}.css"
    style.parent.mkdir(parents=True, exist_ok=True)
    # the volume has a colour, and a reading system for books often knows no color-mix(), so the pale colour is computed here
    colour = volume.meta["colour"]
    pale = "#" + "".join(f"{round(255 - (255 - int(colour[i : i + 2], 16)) * 0.06):02x}" for i in (1, 3, 5))
    css = (ROOT / "web/epub.css").read_text(encoding="utf-8").replace("#1d4ed8", colour).replace("TINT", pale)
    if volume.level == "elementary":
        css += "figcaption{font-size:1em}\n"  # a caption asks the child something, so it is as large as the story
    style.write_text(css, encoding="utf-8")
    tool("pandoc", "--from", "markdown", "--to", "epub3", "--math-method=mathml", "--css", style, "--toc", "--toc-depth=2",
         "--split-level=2", "--epub-cover-image", cover(volume, lang, "png"), *metadata(volume, lang, version),
         "--metadata", f"identifier=https://github.com/tamnd/math3-tales/{volume.code}/{lang}", "--output", target, stdin=whole_numbers(text))
    return target


def build_pdf(volume, lang, version):
    work = BUILD / "tex" / f"{volume.code}-{lang}"
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)

    def picture(tale, name):
        out = work / f"{tale.id.replace('/', '-')}-{Path(name).stem}.pdf"
        tool("rsvg-convert", "--format", "pdf", "--output", out, tale.path / "figs" / name)
        return out.name

    text = assemble(volume, lang, picture)
    for extra in (ROOT / "tex").glob("*.[os]t[fy]"):
        shutil.copy(extra, work)
    shutil.copy(cover(volume, lang, "pdf"), work / "cover.pdf")
    tool("pandoc", "--from", "markdown", "--to", "latex", "--top-level-division=chapter", "--lua-filter", ROOT / "tex/blocks.lua",
         "--template", ROOT / "tex/book.tex", *metadata(volume, lang, version), "--output", work / "book.tex", stdin=text, cwd=work)
    tool("tectonic", "--keep-logs", "book.tex", cwd=work)
    log = (work / "book.log").read_text(encoding="utf-8", errors="replace")
    if missing := sorted(set(re.findall(r"Missing character: There is no (.+?) in font", log))):
        raise RuntimeError(f"{volume.code} {lang}: the fonts have no {', '.join(missing)}")
    lines = (work / "book.tex").read_text(encoding="utf-8").split("\n")
    wide = {lines[int(where) - 1][:160]: points for points, where in
            re.findall(r"Overfull \\hbox \((\d+)\.\d+pt too wide\)[^\n]*?lines? (\d+)", log) if int(points) > 12}
    # the outer margin is 50 points wide: a formula that stays well inside it is a warning, a longer one stops the build
    formulas = {line: int(points) for line, points in wide.items() if line.startswith("\\[")}
    for line, points in formulas.items():
        print(f"::warning title=Wide formula::{volume.code} {lang}: {points} points too wide, split it with aligned or gathered: {line}")
    if max(formulas.values(), default=0) > 30:
        raise RuntimeError(f"{volume.code} {lang}: a formula is too wide for the page, see the warnings above")
    if tables := [points for line, points in wide.items() if line.startswith("\\begin{longtable}")]:
        print(f"{volume.code} {lang}: tables that are too wide, in points: {', '.join(tables)}")
    pages = re.search(r"Output written on .*?\((\d+) page", log.replace("\n", ""))
    target = BUILD / volume.file(lang, "pdf")
    shutil.copy(work / "book.pdf", target)
    return target, int(pages[1]) if pages else 0


def digest(*parts):
    """One checksum of texts, bytes and files. The length of each part goes in too, so that two lists never look the same."""
    total = hashlib.sha256()
    for part in parts:
        data = part.read_bytes() if isinstance(part, Path) else part.encode() if isinstance(part, str) else part
        total.update(b"%d:" % len(data) + data)
    return total.hexdigest()


def shared_key(kind):
    """What all books of a kind depend on: the versions of the tools, the templates and the code that makes the book."""
    pins = [line for line in (ROOT / "EDITION").read_text(encoding="utf-8").splitlines() if not line.startswith("handbook_tag")]
    files = [ROOT / "web/epub.css"] if kind == "epub" else [p for p in sorted((ROOT / "tex").iterdir()) if p.is_file()]
    build = {"epub": build_epub, "pdf": build_pdf}[kind]
    code = [inspect.getsource(f) for f in (tool, whole_numbers, answer_list, dress, assemble, place, cover, metadata, build)]
    return digest("\n".join(pins), *files, *code)


def book_key(volume, lang, kind, shared):
    """The checksum of all that a book is made of, but not of the version that is printed in it."""
    used = []

    def picture(tale, name):
        used.append(tale.path / "figs" / name)
        return used[-1].relative_to(ROOT).as_posix()

    text = assemble(volume, lang, picture)
    return digest(shared, text, json.dumps(metadata(volume, lang, "")), ROOT / "figs/covers" / f"{volume.code}-{lang}.svg", *used)


def last_release(folder):
    """The file books.json of the last release, with only the books whose file is there and has the right checksum."""
    path = Path(folder or "") / "books.json"
    data = json.loads(path.read_text(encoding="utf-8")) if folder and path.exists() else {}
    if data.get("format") != 1:
        return {"books": {}, "pages": {}}
    data["books"] = {n: b for n, b in data["books"].items() if (path.parent / n).is_file() and digest_file(path.parent / n) == b["sha256"]}
    return data


def digest_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(args):
    vols = volumes(args.names)
    BUILD.mkdir(exist_ok=True)
    kinds = args.only.split(",")
    if "web" in kinds:
        build_web(vols, args.version)
    report = {v.code: {"title": v.meta["title"]["en"], "handbook": v.meta["handbook"], "level": v.level, "tales": len(v.tales) - v.workshops,
                       "all": sum(k[0] == v.code for k in handbook()), "chapters": len(v.chapters), "pages": {}, "files": {}, "since": {}} for v in vols}
    jobs = [(k, v, lang) for k in ("pdf", "epub") if k in kinds for v in vols for lang in LANGS]
    last, shared, books, made = last_release(args.reuse)["books"], {k: shared_key(k) for k in ("pdf", "epub")}, {}, []

    def one(job):
        kind, volume, lang = job
        name, key = volume.file(lang, kind), book_key(volume, lang, kind, shared[kind])
        old = last.get(name)
        if old and old["key"] == key:
            shutil.copy(Path(args.reuse) / name, BUILD / name)
            return job, old, False
        try:
            path, pages = (build_epub(volume, lang, args.version), 0) if kind == "epub" else build_pdf(volume, lang, args.version)
        except (RuntimeError, SystemExit) as fault:
            # one bad book does not stop the release: its last good file stays, and the old key makes the next build try again
            if not old:
                raise
            print(f"::error title=The book of the last release stays::{name}: {' '.join(str(fault).split())[-300:]}")
            shutil.copy(Path(args.reuse) / name, BUILD / name)
            return job, old, False
        return job, {"key": key, "sha256": digest_file(path), "version": args.version, "pages": pages}, True

    with ThreadPoolExecutor(WORKERS) as pool:
        for (kind, volume, lang), book, new in pool.map(one, jobs):
            path = BUILD / volume.file(lang, kind)
            books[path.name] = book
            report[volume.code]["files"][f"{lang}.{kind}"] = path.name
            report[volume.code]["since"][f"{lang}.{kind}"] = book["version"]
            if kind == "pdf":
                report[volume.code]["pages"][lang] = book["pages"]
            if new:
                made.append(path.name)
            print(f"{path.name}: {path.stat().st_size // 1024} KB" + (f", {book['pages']} pages" if book["pages"] else "")
                  + ("" if new else f", not changed since {book['version']}"))
    if jobs:
        print(f"books: {len(made)} made, {len(jobs) - len(made)} taken from the last release")
    (BUILD / "made.txt").write_text("".join(f"{name}\n" for name in made), encoding="utf-8")
    (BUILD / "books.json").write_text(json.dumps({"format": 1, "books": books, "pages": {}}, indent=1) + "\n", encoding="utf-8")
    (BUILD / "report.json").write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    return False


def numbers(version):
    return [int(n) for n in re.findall(r"\d+", version)]


def notes(args):
    report = json.loads((BUILD / "report.json").read_text(encoding="utf-8"))
    base = f"https://github.com/tamnd/math3-tales/releases/download/{args.version}"
    print("| Volume | Handbook | Tales | Pages | English | Vietnamese | Changed in |\n| --- | --- | --- | --- | --- | --- | --- |")
    for code, r in report.items():
        links = [" · ".join(f"[{k.upper()}]({base}/{r['files'][f'{lang}.{k}']})" for k in ("pdf", "epub") if f"{lang}.{k}" in r["files"]) for lang in LANGS]
        changed = max(r["since"].values(), key=numbers, default="")
        print(f"| {code} {r['title']} | {r['handbook']} | {r['tales']} of {r['all']} | {r['pages'].get('en', '')} | {links[0]} | {links[1]} | {changed} |")
    print("\nA book that did not change is the same file as in the release of the last column, and has the number of that release on its second page.")
    print(f"\nThe web edition, with the plays: [math3-tales-web.zip]({base}/math3-tales-web.zip). Unzip it and open `index.html`. It needs no network.\n")
    print("These tales are drafts. The numbers are checked by programs. No second person and no test reader has read them yet. "
          "If a sentence stops you, please open an issue.")
    return False


# ---------------------------------------------------------------- plays


def chrome():
    for name in (os.environ.get("CHROME", ""), "google-chrome", "chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        if name and (path := shutil.which(name)):
            return path
    sys.exit("tales: Chrome is not installed. Set CHROME to its path.")


def plays(args):
    """Open each page of the web edition without a window. A play that starts marks its box with data-ready."""
    browser, bad, web = chrome(), 0, BUILD / "web"
    pages = sorted(web.glob("??/*/*.html"))
    if args.names:  # "A1" is a volume, "A1/09" is a chapter, "A1/09-02" is a tale
        starts = tuple(n.lower() + ("" if "/" in n else "/") for n in args.names)
        pages = [p for p in pages if f"{p.parent.name}/{p.stem}".lower().startswith(starts)]
    kit = digest(*sorted((web / "kit").iterdir()))

    def key(page):
        folder = web / page.parent.name / page.stem
        return digest(kit, page, *(p for p in sorted(folder.rglob("*")) if p.is_file()))

    keys = {str(p.relative_to(web)): key(p) for p in pages}
    known = last_release(args.reuse)["pages"]
    pages, everything = [p for p in pages if known.get(name := str(p.relative_to(web))) != keys[name]], len(pages)
    turn = (Path(tempfile.gettempdir()) / "math3-tales-plays.lock").open("w")
    fcntl.flock(turn, fcntl.LOCK_EX)  # several checkouts on one computer take turns

    def dump(page):
        profile = BUILD / "chrome" / f"{page.parent.parent.name}-{page.parent.name}-{page.stem}"
        flags = ("--headless=new", "--disable-gpu", "--no-first-run", "--virtual-time-budget=2000", "--window-size=360,800")
        dom = ""
        for _ in range(3):  # a busy computer can give an empty page
            try:
                run = subprocess.run([browser, *flags, f"--user-data-dir={profile}", "--dump-dom", page.as_uri()],
                                     capture_output=True, text=True, timeout=90, check=False)
            except subprocess.TimeoutExpired:  # one slow page must not stop the check of all others
                continue
            dom = run.stdout
            if "data-checked=" in dom:
                break
        return page, dom

    with ThreadPoolExecutor(WORKERS) as pool:
        for page, dom in pool.map(dump, pages):
            boxes, ready = len(re.findall(r'<div id="[\w-]+" class="play"', dom)), dom.count("data-ready=")
            wide = re.search(r'data-wide="(\d+)"', dom)
            quiet = "/play.js" not in dom  # a tale without a play is right when its page asks for no program
            if "data-checked=" not in dom or bool(boxes) == quiet or boxes != ready or wide:
                bad += 1
                print(f"{page.relative_to(BUILD)}: {boxes} plays, {ready} started" + (f", {wide[1]} px too wide for a phone" if wide else ""))
    shutil.rmtree(BUILD / "chrome", ignore_errors=True)
    path = BUILD / "books.json"
    if path.exists() and not bad:
        data = json.loads(path.read_text(encoding="utf-8"))
        path.write_text(json.dumps(data | {"pages": keys}, indent=1) + "\n", encoding="utf-8")
    same = everything - len(pages)
    print(f"tales plays: {len(pages)} pages, {bad} bad" + (f", {same} are the same as in the last release" if same else ""))
    return bool(bad) or not everything


def look(args):
    """One photograph for each tale, with its pictures side by side: English on the left, Vietnamese on the right."""
    browser, out = chrome(), BUILD / "look"
    out.mkdir(parents=True, exist_ok=True)
    turn = (Path(tempfile.gettempdir()) / "math3-tales-plays.lock").open("w")
    fcntl.flock(turn, fcntl.LOCK_EX)
    for tale in [t for v in volumes() for t in v.tales if chosen(t, args.names)]:
        cells, high = [], 0
        for svg in sorted(tale.path.glob("figs/*.svg")):
            w, h = re.search(r'viewBox="0 0 (\S+) ([^"]+)"', svg.read_text(encoding="utf-8")).groups()
            cells.append(f'<figure><img src="{svg.as_uri()}">{svg.name}</figure>')
            high += 660 * float(h) / float(w) + 34
        name = tale.id.replace("/", "-")
        page = out / f"{name}.html"
        page.write_text('<style>body{margin:8px;font:13px sans-serif;display:grid;grid-template-columns:660px 660px;gap:8px}figure{margin:0}'
                        "img{width:658px;display:block;border:1px solid #ccc}</style>" + "".join(cells), encoding="utf-8")
        tool(browser, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={out / 'chrome'}", "--hide-scrollbars",
             f"--window-size=1344,{int(high / 2) + 60}", f"--screenshot={out / name}.png", page.as_uri())
        print(f"build/look/{name}.png: {len(cells)} pictures")
    shutil.rmtree(out / "chrome", ignore_errors=True)
    return False


# ---------------------------------------------------------------- handbook


def sections(args):
    """One line for each numbered section: volume, title, level, year, chapter, title, section, title."""
    root, out = Path(args.checkout) / "content", []
    folders = {p.name.split("-")[0]: p for p in root.iterdir() if p.is_dir()}
    for code in load(root / "series.yaml")["volumes"]:
        meta = load(folders[code] / "volume.yaml")
        for chapter in meta["chapters"]:
            folder = folders[code] / chapter
            if not (folder / "chapter.yaml").exists():
                continue
            title = load(folder / "chapter.yaml").get("title", "")
            for path in sorted(folder.glob("[0-9][0-9]-*.md")):
                name = front_matter(path.read_text(encoding="utf-8"))[0]["title"]
                out.append("\t".join([code, meta["title"], meta["level"], str(meta.get("year") or ""), chapter, title, path.stem, str(name)]))
    (ROOT / "handbook/sections.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    rows = ["\t".join([v["code"], v["title"], v["level"], " ".join(v["prerequisites"])]) for v in load(root.parent / "roadmap.yaml")["volumes"]]
    (ROOT / "handbook/volumes.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"tales handbook: {len(out)} sections, {len(rows)} volumes")
    return False


# ---------------------------------------------------------------- atlas

LANDS = {
    "S": ("Red Roof Village", "The village by the sea with the white lighthouse. Professor Abel lives here."),
    "F": ("The Kingdom of Why", "The land of reasons and exact words."),
    "A": ("The Valley of Engines", "The land of machines, moves and symmetries. Vectoria is the town at its gate."),
    "N": ("The Long River", "The land of nearness without an end. The river rises at N1, crosses the mountains of N2 and ends in the ocean of N7."),
    "G": ("The Land without Rulers", "The land of shape. Its capital is Topolia."),
    "T": ("The Bell Hills", "The land of whole numbers. There is a bell on each hill, and people listen for the bells that ring together."),
    "D": ("The Archipelago of Bridges", "The land of separate things: islands, guests, roads and games."),
    "P": ("The Kingdom of Chance", "The land of what we can expect from things that we cannot know."),
    "C": ("The Workshop Quarter", "The land where ideas are put to work, and where an answer has a cost."),
    "X": ("The Frontier of Fog", "The land whose maps are not finished. Each tale here gives the date of its map."),
}


def table(path):
    return [line.split("\t") for line in (ROOT / path).read_text(encoding="utf-8").splitlines()]


def atlas_text():
    """The atlas: one place for each volume of the roadmap, and one track for each direct prerequisite."""
    places = {code: (name, sight) for code, name, sight in table("world/places.tsv")}
    vols = [(code, title, level, needs.split()) for code, title, level, needs in table("handbook/volumes.tsv")]
    if set(places) != {v[0] for v in vols} or len({name for name, _ in places.values()}) != len(places):
        raise RuntimeError("world/places.tsv: each volume of handbook/volumes.tsv needs one place, and no two places have the same name")
    leaves = {v[0]: [w[0] for w in vols if v[0] in w[3]] for v in vols}
    tracks = [(a, v[0]) for v in vols for a in v[3]]
    out = [
        "# The atlas",
        "This page is made by a program. Do not edit it. Change `world/places.tsv` and run `uv run tools/tales.py atlas`.",
        f"Each of the {len(vols)} volumes in the roadmap of the handbook has a place in the world of the tales. A track goes from a volume to "
        f"each volume that needs it. There are {len(tracks)} tracks, and {sum(a[0] != b[0] for a, b in tracks)} of them cross from one land to "
        "another. No train runs on a track that is not in the roadmap.",
        "The first sight is the first odd thing that a traveller sees at the place. It is a proposal for the writer of the volume. The writer "
        "checks it against the handbook before the first tale uses it.",
        "| Land | Shelf | Stations | What it is |\n| --- | --- | --- | --- |\n"
        + "\n".join(f"| {n} | {s} | {sum(v[0][0] == s for v in vols)} | {t} |" for s, (n, t) in LANDS.items()),
    ]
    busy = sorted(leaves, key=lambda c: -len(leaves[c]))[:12]
    out.append("The stations with the most departures are " + ", ".join(f"{c} ({len(leaves[c])})" for c in busy) + ".")
    for shelf, (name, _) in LANDS.items():
        rows = [f"| {c} | {t} | {places[c][0]} | {lv} | {places[c][1]} | {', '.join(needs) or 'the start'} | {', '.join(leaves[c]) or 'no track yet'} |"
                for c, t, lv, needs in vols if c[0] == shelf]
        out += [f"## {name}", "| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |\n| --- | --- | --- | --- | --- | --- | --- |\n"
                + "\n".join(rows)]
    return "\n\n".join(out) + "\n"


def atlas(_):
    (ROOT / "docs/atlas.md").write_text(atlas_text(), encoding="utf-8")
    print("tales atlas: docs/atlas.md")
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)
    p = sub.add_parser("check")
    p.add_argument("names", nargs="*", help="A1 for a volume, A1/09 for a chapter, A1/09-02 for a tale; no name for all tales and documents")
    p.set_defaults(run=check)
    p = sub.add_parser("figs")
    p.add_argument("names", nargs="*")
    p.add_argument("--check", action="store_true", help="a picture that changes is a fault")
    p.set_defaults(run=figs)
    p = sub.add_parser("build")
    p.add_argument("names", nargs="*")
    p.add_argument("--only", default="web,epub,pdf")
    p.add_argument("--version", default="draft")
    p.add_argument("--reuse", metavar="FOLDER", help="the files of the last release: a book whose content did not change is taken from there")
    p.set_defaults(run=build)
    p = sub.add_parser("plays")
    p.add_argument("names", nargs="*", help="A1 for a volume, A1/09 for a chapter, A1/09-02 for a tale; no name for all pages")
    p.add_argument("--reuse", metavar="FOLDER", help="the files of the last release: a page that is the same as there is not opened again")
    p.set_defaults(run=plays)
    p = sub.add_parser("look")
    p.add_argument("names", nargs="+", help="A1/09 for a chapter, A1/09-02 for a tale")
    p.set_defaults(run=look)
    p = sub.add_parser("notes")
    p.add_argument("--version", required=True)
    p.set_defaults(run=notes)
    p = sub.add_parser("handbook")
    p.add_argument("checkout")
    p.set_defaults(run=sections)
    sub.add_parser("atlas").set_defaults(run=atlas)
    args = parser.parse_args()
    try:
        sys.exit(1 if args.run(args) else 0)
    except RuntimeError as error:
        sys.exit(f"tales: {error}")


if __name__ == "__main__":
    main()
