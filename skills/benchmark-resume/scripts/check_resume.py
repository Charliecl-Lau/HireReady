"""Check the format and every bullet of a finished Word resume. Needs only Python 3.8 or later.

  python check_resume.py resume.docx --format template
  python check_resume.py resume.docx --format keep --original original.docx
  python check_resume.py "job copy.docx" --master "master.docx"

A bullet passes when it is one sentence on one line, or on two lines with the second at least 70% full.
With --master, the candidate's own bullets are accepted as they are. A changed bullet may differ only by a few
words and may not take more lines than before.
Exit code 0: everything passed. 1: repair the listed problems and run it again. 2: it could not be checked.
"""

import argparse
import difflib
import os
import re
import struct
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

MIN_FILL = 0.70    # How full the second line of a two-line bullet has to be.
SAME_WORDS = 0.6   # A job copy's bullet that shares less than this with the master was rewritten, not given keywords.
SAFETY = 0.001     # Word rounds widths slightly differently, so a line this close to full counts as wrapped.
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
GLYPHS = "•●○◦▪■□‣⁃·∙➢➤–—-*"
# Free fonts that have the same widths as the originals.
SAME_WIDTHS = {"arial": "liberation sans", "helvetica": "arial", "times new roman": "liberation serif",
               "calibri": "carlito", "cambria": "caladea"}
# Palatino Linotype widths in 1/2048 em, so the HireReady template can be checked where the font is missing.
PALATINO_CHARS = "".join(map(chr, range(32, 127))) + "‘’“”–—•…·"
PALATINO = {}
PALATINO[False, False] = dict(zip(PALATINO_CHARS, map(int, (
    "512 569 760 981 1024 1720 1593 426 682 682 797 1024 512 682 512 656 1024 1024 1024 1024 1024 1024 1024 1024 "
    "1024 1024 512 512 1024 1024 1024 909 1399 1593 1251 1452 1585 1251 1139 1563 1704 690 682 1487 1251 1937 "
    "1702 1610 1237 1610 1368 1075 1255 1593 1479 2048 1366 1366 1366 682 1241 682 1024 1024 682 1024 1133 909 "
    "1251 981 682 1139 1192 596 479 1139 596 1808 1192 1118 1231 1147 809 868 668 1235 1157 1708 1057 1139 1024 "
    "682 1024 682 1024 569 569 1024 1024 1024 2048 1241 2048 512 ").split())))
PALATINO[True, False] = dict(zip(PALATINO_CHARS, map(int, (
    "512 569 789 986 1024 1821 1706 465 682 682 909 1024 512 682 512 606 1024 1024 1024 1024 1024 1024 1024 1024 "
    "1024 1024 512 512 1024 1024 1024 909 1428 1593 1353 1479 1702 1241 1142 1706 1706 797 797 1576 1241 2048 "
    "1706 1706 1250 1706 1462 1251 1366 1593 1593 2048 1366 1366 1366 682 606 682 1024 1024 682 1024 1251 909 "
    "1251 1024 797 1138 1251 682 682 1251 682 1821 1251 1139 1251 1251 797 909 682 1251 1138 1706 1024 1139 1024 "
    "635 1024 635 1024 569 569 1024 1024 1024 2048 1241 2048 512 ").split())))
PALATINO[False, True] = dict(zip(PALATINO_CHARS, map(int, (
    "512 682 1024 980 1024 1821 1593 682 682 682 797 1024 512 682 512 607 1024 1024 1024 1024 1024 1024 1024 1024 "
    "1024 1024 512 512 1024 1024 1024 1024 1399 1479 1251 1366 1593 1251 1138 1479 1593 682 682 1366 1139 1933 "
    "1593 1593 1251 1593 1366 1138 1252 1593 1347 1933 1478 1366 1366 682 1241 682 1024 1024 682 909 948 833 1024 "
    "797 569 1024 1024 569 569 909 569 1593 1139 909 1024 948 797 797 682 1139 1024 1479 1024 1024 909 682 1024 "
    "682 1024 569 569 1024 1024 1024 2048 1024 2048 512 ").split())))
PALATINO[True, True] = dict(zip(PALATINO_CHARS, map(int, (
    "512 682 1024 987 1024 1821 1706 512 682 682 909 1024 512 796 512 645 1024 1024 1024 1024 1024 1024 1024 1024 "
    "1024 1024 512 512 1024 1024 1024 909 1428 1479 1366 1403 1593 1251 1139 1593 1594 797 797 1479 1251 1933 "
    "1593 1706 1366 1706 1479 1139 1251 1593 1366 2048 1479 1251 1366 682 1241 682 1024 1022 682 1139 1100 909 "
    "1139 909 682 1024 1139 682 682 1139 682 1706 1139 1139 1139 1100 797 909 797 1139 1139 1706 1024 1139 1024 "
    "682 1024 682 1024 570 570 1024 1024 1024 2048 1241 2048 512 ").split())))


def on(element):
    return element is not None and element.get(W + "val") not in ("0", "false", "none")


class Font:
    """Reads character widths straight from a TrueType or OpenType file."""

    def __init__(self, data, offset):
        count = struct.unpack_from(">H", data, offset + 4)[0]
        tables = {}
        for i in range(count):
            tag, _, start, _ = struct.unpack_from(">4sLLL", data, offset + 12 + 16 * i)
            tables[tag] = start
        self.data, self.units = data, struct.unpack_from(">H", data, tables[b"head"] + 18)[0]
        self.hmtx, self.metrics = tables[b"hmtx"], struct.unpack_from(">H", data, tables[b"hhea"] + 34)[0]
        cmap, self.maps = tables[b"cmap"], []
        for i in range(struct.unpack_from(">H", data, cmap + 2)[0]):
            platform, _, start = struct.unpack_from(">HHL", data, cmap + 4 + 8 * i)
            if platform in (0, 3) and struct.unpack_from(">H", data, cmap + start)[0] == 4:
                self.maps.append(cmap + start)

    def width(self, char):
        code = ord(char)
        for table in self.maps:
            double = struct.unpack_from(">H", self.data, table + 6)[0]
            for i in range(0, double, 2):
                if struct.unpack_from(">H", self.data, table + 14 + i)[0] < code:
                    continue
                first = struct.unpack_from(">H", self.data, table + 16 + double + i)[0]
                if first > code:
                    break
                delta = struct.unpack_from(">H", self.data, table + 16 + 2 * double + i)[0]
                where = table + 16 + 3 * double + i
                step = struct.unpack_from(">H", self.data, where)[0]
                glyph = code if not step else struct.unpack_from(">H", self.data, where + step + 2 * (code - first))[0]
                if glyph or not step:
                    glyph = (glyph + delta) & 0xFFFF
                if glyph:
                    return struct.unpack_from(">H", self.data, self.hmtx + 4 * min(glyph, self.metrics - 1))[0] / self.units
                break
        return None


def font_names(handle, offset):
    """Return the family and style names stored in one font."""
    handle.seek(offset)
    head = handle.read(12)
    records = handle.read(16 * struct.unpack_from(">H", head, 4)[0])
    start = next((struct.unpack_from(">4sLL", records, i)[2] for i in range(0, len(records), 16)
                  if records[i:i + 4] == b"name"), None)
    if start is None:
        return set(), set()
    handle.seek(start)
    _, count, strings = struct.unpack(">HHH", handle.read(6))
    table, found = handle.read(12 * count), {1: set(), 2: set()}
    for i in range(count):
        platform, _, _, kind, length, where = struct.unpack_from(">6H", table, 12 * i)
        if kind in found:
            handle.seek(start + strings + where)
            found[kind].add(handle.read(length).decode("latin-1" if platform == 1 else "utf-16-be", "ignore").lower())
    return found[1], found[2]


class Fonts:
    def __init__(self):
        self.files, self.loaded, self.missing = None, {}, set()

    def scan(self):
        home = Path.home()
        places = [Path(os.environ.get("WINDIR", "C:/Windows"), "Fonts"),
                  Path(os.environ.get("LOCALAPPDATA", home), "Microsoft/Windows/Fonts"),
                  home / "Library/Fonts", Path("/Library/Fonts"), Path("/System/Library/Fonts"),
                  Path("/Applications/Microsoft Word.app/Contents/Resources/DFonts"),
                  home / ".fonts", home / ".local/share/fonts", Path("/usr/share/fonts"), Path("/usr/local/share/fonts")]
        self.files = {}
        for path in (p for place in places if place.is_dir() for p in sorted(place.rglob("*"))):
            if path.suffix.lower() not in (".ttf", ".otf", ".ttc"):
                continue
            try:
                with path.open("rb") as handle:
                    head, offsets = handle.read(12), [0]
                    if head[:4] == b"ttcf":
                        count = struct.unpack_from(">L", head, 8)[0]
                        offsets = struct.unpack(f">{count}L", handle.read(4 * count))
                    for offset in offsets:
                        families, styles = font_names(handle, offset)
                        style = (any("bold" in s for s in styles), any("italic" in s or "oblique" in s for s in styles))
                        for family in families:
                            self.files.setdefault((family, *style), (path, offset))
            except (OSError, struct.error):
                continue

    def find(self, family, bold, italic):
        key = (family, bold, italic)
        if key not in self.loaded:
            if self.files is None:
                self.scan()
            name, place = family, None
            while name and not place:
                place = self.files.get((name, bold, italic))
                name = SAME_WIDTHS.get(name)
            self.loaded[key] = Font(place[0].read_bytes(), place[1]) if place else None
        return self.loaded[key]

    def width(self, char, family, bold, italic):
        """Return a character's width in ems."""
        if unicodedata.east_asian_width(char) in "WF":
            return 1.0
        family = family.lower()
        if family == "palatino linotype":
            table = PALATINO[bold, italic]
            base = char if char in table else unicodedata.normalize("NFD", char)[0]
            return table.get(base, table["n"]) / 2048
        font = self.find(family, bold, italic)
        if not font:
            self.missing.add(family)
            return 0.5
        width = font.width(char)
        return width if width is not None else font.width("n") or 0.5


class Resume:
    def __init__(self, path, fonts):
        self.fonts = fonts
        with zipfile.ZipFile(path) as archive:
            def part(name):
                return ET.fromstring(archive.read(name)) if name in archive.namelist() else ET.Element("none")
            self.body = part("word/document.xml").find(W + "body")
            styles, numbering, theme = part("word/styles.xml"), part("word/numbering.xml"), part("word/theme/theme1.xml")
        self.styles = {s.get(W + "styleId"): s for s in styles.iter(W + "style")}
        self.normal = next((i for i, s in self.styles.items()
                            if s.get(W + "type") == "paragraph" and s.get(W + "default") in ("1", "true")), None)
        self.defaults = styles.find(f"{W}docDefaults/{W}rPrDefault/{W}rPr")
        self.theme = {kind: node.get("typeface") for kind in ("major", "minor")
                      for node in theme.iter(f"{A}{kind}Font") for node in node.findall(A + "latin")}
        abstract = {a.get(W + "abstractNumId"): a for a in numbering.iter(W + "abstractNum")}
        self.numbers = {n.get(W + "numId"): abstract.get(n.find(W + "abstractNumId").get(W + "val"))
                        for n in numbering.iter(W + "num")}
        self.paragraphs = []    # (paragraph, available column width in points)
        self.sections = []
        self.collect()

    def chain(self, style_id):
        """Return a style followed by the styles it is based on."""
        found = []
        while style_id in self.styles and self.styles[style_id] not in found:
            found.append(self.styles[style_id])
            parent = found[-1].find(W + "basedOn")
            style_id = parent.get(W + "val") if parent is not None else None
        return found

    def collect(self):
        waiting = []

        def flush(section):
            size, margin, columns = (section.find(W + tag) for tag in ("pgSz", "pgMar", "cols"))
            value = lambda node, name, default: float(node.get(W + name, default)) / 20 if node is not None else default / 20
            page = tuple(value(size, k, d) for k, d in (("w", 12240), ("h", 15840)))
            margins = tuple(value(margin, k, 1440) for k in ("left", "right", "top", "bottom"))
            count = int(columns.get(W + "num", 1)) if columns is not None else 1
            width = (page[0] - margins[0] - margins[1] - (count - 1) * value(columns, "space", 720)) / count
            self.sections.append((page, margins))
            self.paragraphs += [(p, cell or width) for p, cell in waiting]
            waiting.clear()

        def walk(node, cell):
            for child in node:
                if child.tag == W + "p":
                    waiting.append((child, cell))
                    section = child.find(f"{W}pPr/{W}sectPr")
                    if section is not None:
                        flush(section)
                elif child.tag == W + "tc":
                    size = child.find(f"{W}tcPr/{W}tcW")
                    fixed = size is not None and size.get(W + "type") == "dxa"
                    walk(child, float(size.get(W + "w")) / 20 - 10.8 if fixed else cell)
                elif child.tag == W + "sectPr":
                    flush(child)
                elif child.tag != W + "tcPr":
                    walk(child, cell)
        walk(self.body, None)

    def style_of(self, paragraph):
        node = paragraph.find(f"{W}pPr/{W}pStyle")
        return self.chain(node.get(W + "val") if node is not None else self.normal)

    def layout(self, paragraph):
        """Return whether Word adds a list marker, and the left, right and first-line indents in points."""
        indents, listed = {}, None
        for source in [paragraph, *self.style_of(paragraph)]:
            properties = source.find(W + "pPr")
            if properties is None:
                continue
            nodes, number = [properties.find(W + "ind")], properties.find(W + "numPr")
            if number is not None and listed is None:
                number_id, level = (number.find(W + tag) for tag in ("numId", "ilvl"))
                definition = self.numbers.get(number_id.get(W + "val")) if number_id is not None else None
                listed = definition is not None
                if listed:
                    wanted = level.get(W + "val") if level is not None else "0"
                    nodes += [l.find(f"{W}pPr/{W}ind") for l in definition.iter(W + "lvl") if l.get(W + "ilvl") == wanted]
            for node in nodes:
                for name, value in (node.attrib.items() if node is not None else ()):
                    name = {"start": "left", "end": "right"}.get(name.replace(W, ""), name.replace(W, ""))
                    if name in ("left", "right", "hanging", "firstLine"):
                        if name in ("hanging", "firstLine") and {"hanging", "firstLine"} & set(indents):
                            continue
                        indents.setdefault(name, float(value) / 20)
        first = indents.get("firstLine", 0) - indents.get("hanging", 0)
        return bool(listed), indents.get("left", 0), indents.get("right", 0), first

    def characters(self, paragraph):
        """Return each visible character with its font, size, bold, italic and extra spacing."""
        found, paragraph_styles = [], self.style_of(paragraph)
        deleted = {run for gone in paragraph.iter(W + "del") for run in gone.iter(W + "r")}
        for run in paragraph.iter(W + "r"):
            if run in deleted:
                continue
            own = run.find(W + "rPr")
            chosen = own.find(W + "rStyle") if own is not None else None
            sources = [own, *(s.find(W + "rPr") for s in self.chain(chosen.get(W + "val") if chosen is not None else None)),
                       *(s.find(W + "rPr") for s in paragraph_styles), self.defaults]
            sources = [s for s in sources if s is not None]
            first = lambda tag: next((s.find(W + tag) for s in sources if s.find(W + tag) is not None), None)
            if on(first("vanish")):
                continue
            family = None
            for source in sources:
                fonts = source.find(W + "rFonts")
                if fonts is not None and not family:
                    themed = fonts.get(W + "asciiTheme")
                    family = self.theme.get(themed[:5]) if themed else fonts.get(W + "ascii")
            size, spacing = first("sz"), first("spacing")
            look = (family or "Times New Roman", float(size.get(W + "val")) / 2 if size is not None else 10.0,
                    on(first("b")), on(first("i")), float(spacing.get(W + "val", 0)) / 20 if spacing is not None else 0.0)
            for node in run:
                text = {W + "t": node.text or "", W + "tab": "\t", W + "br": "\n", W + "noBreakHyphen": "\u2011"}.get(node.tag, "")
                found += [(char, look) for char in (text.upper() if on(first("caps")) else text)]
        return found

    def bullets(self):
        """Yield the paragraph number, heading above, text, laid-out lines, look and left indent of every bullet."""
        heading = ""
        for number, (paragraph, column) in enumerate(self.paragraphs, 1):
            characters = self.characters(paragraph)
            text = "".join(c for c, _ in characters).strip()
            if not text:
                continue
            listed, left, right, first = self.layout(paragraph)
            typed = not listed and re.match(rf"\s*[{re.escape(GLYPHS)}]\s+", "".join(c for c, _ in characters))
            if not listed and not typed:
                heading = text.split("\t")[0]
                continue
            lead = 0.0
            if typed:
                marker, characters = characters[:typed.end()], characters[typed.end():]
                text = "".join(c for c, _ in characters).strip()
                # A typed marker is followed by a tab to the text indent, or by plain spaces that push the text along.
                if "\t" not in "".join(c for c, _ in marker) or first >= 0:
                    lead = first + sum(self.measure(c, look) for c, look in marker if c != "\t")
            yield number, heading, text, self.wrap(characters, column - left - right, lead), characters, left

    def measure(self, char, look):
        family, size, bold, italic, spacing = look
        return self.fonts.width(" " if char == "\u00a0" else char, family, bold, italic) * size + spacing

    def wrap(self, characters, available, lead):
        """Break text the way Word does and return (line text, share of the width used)."""
        pieces, piece = [], []
        for i, (char, look) in enumerate(characters):
            following = characters[i + 1][0] if i + 1 < len(characters) else ""
            piece.append((char, look))
            wide = lambda c: bool(c) and unicodedata.east_asian_width(c) in "WF"
            closing = following and following in "，。、；：！？）」』】》〉”’%"
            opening = char in "（「『【《〈“‘"
            if char in " \t\n" and following not in (" ", "\t") or char in "-–—" and following not in ("", " ") \
                    or (wide(char) or wide(following)) and following != " " and not closing and not opening:
                pieces.append(piece)
                piece = []
        pieces.append(piece)
        limit, lines, text, used, ink = available * (1 - SAFETY), [], "", lead, lead
        for piece in pieces:
            word = sum(self.measure(c, look) for c, look in piece)
            visible = piece[:]
            while visible and visible[-1][0] in " \t\n":
                visible.pop()
            solid = sum(self.measure(c, look) for c, look in visible)
            if text and used + solid > limit:
                lines.append((text.strip(), ink / available))
                text, used, ink = "", 0.0, 0.0
            if visible:
                ink = used + solid
            text, used = text + "".join(c for c, _ in piece), used + word
            if piece and piece[-1][0] == "\n":
                lines.append((text.strip(), ink / available))
                text, used, ink = "", 0.0, 0.0
        if text.strip():
            lines.append((text.strip(), ink / available))
        return lines


SHORT_FORMS = re.compile(r"\b(?:[A-Z]|Mr|Mrs|Ms|Dr|Prof|Inc|Ltd|Co|Corp|St|vs|etc|approx|No|e\.g|i\.e|U\.S|U\.K|Ph\.D)\.$")


def sentences(text):
    """Count sentences. A full stop after an abbreviation or an initial does not end one."""
    count = 1
    for end in re.finditer(r"[.!?][”’\")]*\s+(?=[“‘\"(]?[A-Z0-9])|[。！？](?=.)", text):
        if not SHORT_FORMS.search(text[:end.start() + 1]):
            count += 1
    return count


def bullet_problems(text, lines):
    problems, repair = [], []
    if sentences(text) > 1:
        problems.append(f"{sentences(text)} sentences")
        repair.append("Write one sentence, or split separate claims into separate bullets.")
    if len(lines) > 2:
        problems.append(f"{len(lines)} lines")
    elif len(lines) == 2 and lines[1][1] < MIN_FILL:
        problems.append(f"2 lines, second line {lines[1][1]:.0%} full, needs {MIN_FILL:.0%}")
    if len(lines) > 1 and (len(lines) > 2 or lines[1][1] < MIN_FILL):
        # The text before the wrap filled about one line, so its length gives the room available.
        extra = max(1, len(text) - int(len(lines[0][0]) / max(lines[0][1], 0.01) * 0.98))
        repair.append(f"Cut about {extra} characters to fit one line.")
    return problems, " ".join(repair)


def format_problems(resume, kind, original):
    problems, page, margins = [], *resume.sections[0]
    inches = lambda values: " x ".join(f"{v / 72:.2f}" for v in values)
    looks = lambda r: {look[0] for p, _ in r.paragraphs for c, look in r.characters(p) if c.strip()}
    bullets = lambda r: {(look[1], round(left)) for *_, characters, left in r.bullets() for c, look in characters if c.strip()}
    if kind == "template":
        if not any(abs(page[0] - w) < 1 and abs(page[1] - h) < 1 for w, h in ((595.3, 841.9), (612, 792))):
            problems.append(f"Page is {inches(page)} in. The template uses A4 or Letter.")
        if any(abs(m - 36) > 1 for m in margins):
            problems.append(f"Margins are {inches(margins)} in. The template uses 0.50 on every side.")
        if looks(resume) - {"Palatino Linotype"}:
            problems.append(f"Fonts found: {', '.join(sorted(looks(resume)))}. The template uses only Palatino Linotype.")
        if bullets(resume) - {(10.0, 18)}:
            problems.append("Bullets must be 10 pt with the text indented 0.25 in. Found: "
                            + ", ".join(f"{s:g} pt at {l / 72:.2f} in" for s, l in sorted(bullets(resume))) + ".")
        return problems
    was_page, was_margins = original.sections[0]
    if any(abs(a - b) > 1 for a, b in zip(page, was_page)):
        problems.append(f"Page changed from {inches(was_page)} to {inches(page)} in.")
    if any(abs(a - b) > 1 for a, b in zip(margins, was_margins)):
        problems.append(f"Margins changed from {inches(was_margins)} to {inches(margins)} in.")
    if looks(resume) - looks(original):
        problems.append(f"Fonts not in the original: {', '.join(sorted(looks(resume) - looks(original)))}.")
    if bullets(original) and bullets(resume) - bullets(original):
        problems.append("Bullet size or indent changed to " + ", ".join(
            f"{s:g} pt at {l / 72:.2f} in" for s, l in sorted(bullets(resume) - bullets(original))) + ".")
    return problems


def words(text):
    # Chinese has no spaces, so each character counts as a word.
    return re.findall(r"[\u3400-\u9fff]|[^\W\u3400-\u9fff]+", text.lower())


def job_copy_problems(text, lines, master_text, master_lines):
    """Hold a job copy's bullet to its master wording instead of the length rule."""
    if text == master_text:
        return [], ""
    problems = []
    if difflib.SequenceMatcher(None, words(master_text), words(text), autojunk=False).ratio() < SAME_WORDS:
        problems.append("more than keywords changed")
    if len(lines) > len(master_lines) and bullet_problems(text, lines)[0]:
        problems.append(f"{len(lines)} lines, was {len(master_lines)} in the master")
    return problems, f"Return to the master wording and change only the keywords: {master_text}"


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("resume", type=Path)
    parser.add_argument("--format", choices=["template", "keep"], help="the format the candidate chose")
    parser.add_argument("--original", type=Path, help="the candidate's own Word file, needed with --format keep")
    parser.add_argument("--master", type=Path, help="the master resume, to check a job copy made from it")
    args = parser.parse_args()
    if args.master:
        if args.format or args.original:
            parser.error("--master already keeps the master's format, so leave out --format and --original")
        args.format, args.original = "keep", args.master
    if not args.format:
        parser.exit(2, "STOP: --format is missing. Ask the candidate whether to keep the current format or use the "
                       "HireReady template, wait for the answer, then run this again. Do not choose for them.\n")
    if args.format == "keep" and not args.original:
        parser.exit(2, "STOP: --format keep needs --original with the candidate's own Word file.\n")
    fonts = Fonts()
    try:
        resume = Resume(args.resume, fonts)
        original = Resume(args.original, fonts) if args.format == "keep" else None
        layout, found = format_problems(resume, args.format, original), list(resume.bullets())
    except (OSError, KeyError, zipfile.BadZipFile, ET.ParseError) as error:
        parser.exit(2, f"NOT CHECKED: not a readable .docx file ({error}).\n")
    if not found:
        parser.exit(2, "NOT CHECKED: no bullets found. Use Word's bullet list, not text boxes or images.\n")
    master = list(original.bullets()) if args.master else []
    if args.master and len(master) != len(found):
        layout.append(f"The master has {len(master)} bullets and this copy has {len(found)}. Keep every bullet in its place.")
        master = []
    for problem in layout:
        print(f"FORMAT: {problem}")
    failed = 0
    for index, (number, heading, text, lines, _, _) in enumerate(found, 1):
        if master:
            problems, repair = job_copy_problems(text, lines, *master[index - 1][2:4])
        else:
            problems, repair = bullet_problems(text, lines)
        if not problems:
            continue
        failed += 1
        print(f"\nBULLET {index} (paragraph {number}, under “{heading}”): {'; '.join(problems)}\n  Text: {text}")
        for i, (line, fill) in enumerate(lines, 1):
            print(f"  Line {i} ({fill:.0%}): {line}")
        print(f"  Repair: {repair}")
    if fonts.missing:
        print(f"\nNOT CHECKED: widths are guesses because these fonts are not installed: {', '.join(sorted(fonts.missing))}. "
              "Check the lines in a rendered copy.")
    result = "FAIL" if failed or layout else "NOT CHECKED" if fonts.missing else "PASS"
    print(f"\nRESULT: {result}. {len(found) - failed} of {len(found)} bullets passed. "
          f"{'Format matches' if not layout else f'{len(layout)} format problem(s) against'} "
          f"{'the HireReady template' if args.format == 'template' else 'the master' if args.master else 'the original'}.")
    if result == "FAIL":
        print("Repair these and run the check again. Do not send the file to the candidate yet.")
    sys.exit({"PASS": 0, "FAIL": 1}.get(result, 2))


if __name__ == "__main__":
    main()
