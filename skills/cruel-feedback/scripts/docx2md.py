"""DOCX -> Markdown with the standard library only (no pandoc needed).

Usage: python -I docx2md.py input.docx output.md
Keeps headings, list items, tables, footnotes and endnotes. Tracked changes are
read as accepted. Everything a reviewer could miss is reported on stderr.
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
SKIP = {W + "del", W + "moveFrom", W + "pPr", W + "rPr", MC + "Fallback"}


def text(node):
    out = []
    for c in node:
        if c.tag in SKIP:
            continue
        if c.tag == W + "t":
            out.append(c.text or "")
        elif c.tag == W + "tab":
            out.append("\t")
        elif c.tag in (W + "br", W + "cr"):
            out.append("\n")
        elif c.tag == W + "noBreakHyphen":
            out.append("-")
        elif c.tag in (W + "footnoteReference", W + "endnoteReference"):
            kind = "fn" if "footnote" in c.tag else "en"
            out.append(f"[^{kind}{c.get(W + 'id')}]")
        else:
            out.append(text(c))
    return "".join(out)


def heading_levels(styles):
    levels = {}
    for s in styles.iter(W + "style") if styles is not None else ():
        name = s.find(W + "name")
        m = re.fullmatch(r"heading (\d)", name.get(W + "val", "").lower()) if name is not None else None
        if m:
            levels[s.get(W + "styleId")] = int(m.group(1))
        elif name is not None and name.get(W + "val", "").lower() == "title":
            levels[s.get(W + "styleId")] = 1
    return levels


def paragraph(p, levels):
    body = text(p).strip()
    if not body:
        return ""
    ppr = p.find(W + "pPr")
    if ppr is not None:
        style = ppr.find(W + "pStyle")
        level = levels.get(style.get(W + "val")) if style is not None else None
        if level:
            return "#" * min(level, 6) + " " + body
        num = ppr.find(W + "numPr")
        if num is not None:
            lvl = num.find(W + "ilvl")
            return "  " * int(lvl.get(W + "val", 0) if lvl is not None else 0) + "- " + body
    return body


def blocks(parent, levels):
    for c in parent:
        if c.tag == W + "p":
            yield paragraph(c, levels)
        elif c.tag == W + "tbl":
            rows = []
            for tr in c.iter(W + "tr"):
                cells = [" / ".join(filter(None, blocks(tc, levels))) for tc in tr.findall(W + "tc")]
                rows.append("| " + " | ".join(x.replace("\n", " ").replace("|", "\\|") for x in cells) + " |")
                if len(rows) == 1:
                    rows.append("|" + " --- |" * len(cells))
            yield "\n".join(rows)
        elif c.tag not in SKIP:  # content controls, inserted blocks
            yield from blocks(c, levels)


def main(src, dst):
    with zipfile.ZipFile(src) as z:
        names = set(z.namelist())

        def load(name):
            return ET.fromstring(z.read(name)) if name in names else None

        doc = load("word/document.xml")
        if doc is None:
            sys.exit("not a Word document: word/document.xml is missing")
        levels = heading_levels(load("word/styles.xml"))
        parts = [b for b in blocks(doc.find(W + "body"), levels) if b]
        for name, tag, kind in (("footnotes", "footnote", "fn"), ("endnotes", "endnote", "en")):
            root = load(f"word/{name}.xml")
            for n in root.findall(W + tag) if root is not None else ():
                if n.get(W + "type") is None:
                    parts.append(f"[^{kind}{n.get(W + 'id')}]: " + " ".join(filter(None, blocks(n, levels))))
    if not parts:
        sys.exit("no text found (scanned or image-only document?)")
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n\n".join(parts) + "\n")

    def count(*tags):
        return sum(1 for e in doc.iter() if e.tag in {W + t for t in tags})

    changes, images = count("ins", "del", "moveFrom", "moveTo"), count("drawing", "pict")
    if changes:
        print(f"NOTE: {changes} tracked changes, read as accepted", file=sys.stderr)
    if images:
        print(f"NOTE: {images} images or shapes not converted", file=sys.stderr)
    if "word/comments.xml" in names:
        print("NOTE: the document has comments, not converted", file=sys.stderr)
    if any(re.match(r"word/(header|footer)\d*\.xml", n) for n in names):
        print("NOTE: headers and footers not converted", file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
