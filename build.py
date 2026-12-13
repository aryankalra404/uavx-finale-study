#!/usr/bin/env python3
"""Build the C-DAWN finale study book.

    python3 build.py

Reads the chapter sources in src/*.md (a small Markdown subset, described below) and writes one HTML page per
chapter at the top of the repository, plus assets/search-index.js. Standard library only, so it runs anywhere.

Markdown subset
  # Title                      the chapter title (first line; one per file)
  ## Heading {#id}             section heading; {#id} optional (else a slug of the text)
  ### Heading {#id}            sub-section heading
  paragraphs, blank-line separated
  - item / 1. item             lists (one level)
  | a | b |  + |---|---|       tables (first row is the header)
  > text                       quotation
  ::: kind Title               a box until the closing ':::'. kind = qa gives a question that opens on click;
                               say, cue, take, note, warn, src give a labelled box
  <html ...>                   a line starting with '<' is passed through untouched (until the next blank line)
  **bold**, *italic*, `code`, [text](link)

The page order and the sidebar are BOOK below. course.html (the original 7-day course) is kept as it was and is
only linked from here.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

BOOK = [  # (part, file stem, short title for the sidebar)
    ("Start here", "index", "How to use this book"),
    ("Start here", "plan", "Study plan, 14–17 Dec"),
    ("Start here", "lastlook", "Last look before the pitch"),
    ("Start here", "basics", "0. Drones from zero"),
    ("The talk", "pitch", "1. The pitch, slide by slide"),
    ("The talk", "numbers", "2. Every number explained"),
    ("The talk", "cheatsheet", "3. Numbers cheat-sheet"),
    ("The system", "system", "4. System deep dive"),
    ("The system", "hardware", "5. From simulation to hardware"),
    ("Background", "background", "6. Background a judge assumes"),
    ("Background", "prior-art", "7. Literature review in depth"),
    ("Background", "regulation", "8. Regulation and safety in India"),
    ("Defending it", "qa", "9. Professors' Q&A bank"),
    ("Defending it", "limits", "10. Limitations and future work"),
    ("Defending it", "glossary", "11. Glossary"),
]
ARCHIVE = [("course.html", "Original 7-day course, flashcards, animated diagrams")]

BOX_LABEL = {"say": "Say", "cue": "Cue", "take": "The one point to land", "note": "Note", "warn": "Careful",
             "src": "Source", "time": "Time"}


# ---------------------------------------------------------------------------------------------------- markdown
def slug(text: str) -> str:
    s = re.sub(r"<[^>]+>", "", text).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "section"


def esc_text(s: str) -> str:
    """Escape & and < except where they start an entity or a tag, so inline HTML still works."""
    s = re.sub(r"&(?!#?\w+;)", "&amp;", s)
    s = re.sub(r"<(?![a-zA-Z/!])", "&lt;", s)
    return s


def inline(s: str) -> str:
    codes: list[str] = []

    def keep_code(m):
        codes.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        return f"\x00{len(codes) - 1}\x00"

    s = re.sub(r"`([^`]+)`", keep_code, s)
    s = esc_text(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)


def heading_parts(text: str) -> tuple[str, str]:
    m = re.match(r"^(.*?)\s*\{#([\w-]+)\}\s*$", text)
    return (m.group(1), m.group(2)) if m else (text, slug(text))


def md(lines: list[str], heads: list | None = None) -> str:
    out: list[str] = []
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        st = ln.strip()
        if not st:
            i += 1
            continue
        if st.startswith(":::"):
            rest = st[3:].strip()
            kind, _, title = rest.partition(" ")
            j = i + 1
            depth = 0
            while j < n and not (lines[j].strip() == ":::" and depth == 0):
                if lines[j].strip().startswith(":::") and lines[j].strip() != ":::":
                    depth += 1
                elif lines[j].strip() == ":::":
                    depth -= 1
                j += 1
            inner = md(lines[i + 1:j], None)
            if kind == "qa":
                qid = ""
                t, hid = heading_parts(title)
                if "{#" in title:
                    qid = f' id="{hid}"'
                out.append(f'<details class="qa"{qid}><summary>{inline(t)}</summary><div class="ans">{inner}</div></details>')
                if heads is not None and qid:
                    heads.append((4, hid, re.sub(r"<[^>]+>", "", inline(t))))
            else:
                label = inline(title) if title else BOX_LABEL.get(kind, kind.title())
                out.append(f'<div class="box {kind}"><p class="lbl">{label}</p>{inner}</div>')
            i = j + 1
            continue
        if st.startswith("<"):
            j = i
            while j < n and lines[j].strip():
                j += 1
            out.append("\n".join(lines[i:j]))
            i = j
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", st)
        if m:
            lvl = len(m.group(1))
            text, hid = heading_parts(m.group(2))
            if lvl == 1:
                out.append(f"<h1>{inline(text)}</h1>")
            else:
                out.append(f'<h{lvl} id="{hid}"><a class="anchor" href="#{hid}" aria-hidden="true">#</a>{inline(text)}</h{lvl}>')
                if heads is not None:
                    heads.append((lvl, hid, re.sub(r"<[^>]+>", "", inline(text))))
            i += 1
            continue
        if st.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            head, body = cells[0], [r for r in cells[1:] if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
            t = ['<div class="tbl"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"]
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if re.match(r"^(-|\d+\.)\s+", st):
            ordered = bool(re.match(r"^\d+\.", st))
            items: list[str] = []
            while i < n and lines[i].strip():
                s2 = lines[i].strip()
                mm = re.match(r"^(-|\d+\.)\s+(.*)$", s2)
                if mm:
                    items.append(mm.group(2))
                elif items:
                    items[-1] += " " + s2
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if st.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(buf))}</p></blockquote>")
            continue
        buf = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|:::|<|\||>|-\s|\d+\.\s)", lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        if not buf:          # a line the rules above did not take: treat it as a paragraph of its own
            buf = [st]
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------------- page
def plain(s: str) -> str:
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def sidebar(current: str, heads_by_page: dict) -> str:
    out, part = [], None
    for p, stem, short in BOOK:
        if p != part:
            if part is not None:
                out.append("</ul>")
            out.append(f'<p class="part">{html.escape(p)}</p><ul>')
            part = p
        href = f"{stem}.html"
        on = ' class="on" aria-current="page"' if stem == current else ""
        out.append(f'<li><a href="{href}"{on}>{html.escape(short)}</a>')
        if stem == current:
            subs = [h for h in heads_by_page[stem] if h[0] == 2]
            if subs:
                out.append('<ul class="sub">' + "".join(
                    f'<li><a href="#{hid}">{html.escape(t)}</a></li>' for _, hid, t in subs) + "</ul>")
        out.append("</li>")
    out.append("</ul>")
    out.append('<p class="part">Archive</p><ul>' + "".join(
        f'<li><a href="{h}">{html.escape(t)}</a></li>' for h, t in ARCHIVE) + "</ul>")
    return "\n".join(out)


def onpage(heads: list) -> str:
    items = [h for h in heads if h[0] in (2, 3)]
    if len(items) < 2:
        return ""
    return '<p class="otitle">On this page</p><ul>' + "".join(
        f'<li class="l{lvl}"><a href="#{hid}">{html.escape(t)}</a></li>' for lvl, hid, t in items) + "</ul>"


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · C-DAWN finale study book</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@500;600;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/book.css">
<script>try{{var t=localStorage.getItem('book-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body data-page="{stem}">
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <button class="menu" type="button" aria-controls="side" aria-expanded="false">Contents</button>
  <a class="brand" href="index.html">C-DAWN · Finale study book</a>
  <div class="search" role="search">
    <input id="q" type="search" placeholder="Search the book  ( / )" autocomplete="off" aria-label="Search the book">
    <div id="results" class="results" hidden></div>
  </div>
  <button class="theme" type="button" aria-label="Switch light or dark">Dark</button>
</header>
<div class="wrap">
<nav class="side" id="side" aria-label="Book contents">
{sidebar}
</nav>
<main id="main">
<p class="crumb">{part}</p>
{body}
<nav class="pn" aria-label="Previous and next chapter">{prevnext}</nav>
<p class="keys">Keys: <kbd>/</kbd> search · <kbd>[</kbd> previous chapter · <kbd>]</kbd> next chapter · <kbd>t</kbd> top</p>
</main>
<aside class="toc" aria-label="On this page">{onpage}</aside>
</div>
<script src="assets/search-index.js"></script>
<script src="assets/book.js"></script>
</body>
</html>
"""


def build() -> None:
    pages = {}
    for _, stem, _ in BOOK:
        text = (SRC / f"{stem}.md").read_text(encoding="utf-8")
        lines = text.splitlines()
        title = lines[0].lstrip("# ").strip()
        heads: list = []
        body = md(lines, heads)
        pages[stem] = (title, body, heads)
    heads_by_page = {k: v[2] for k, v in pages.items()}
    index = []
    order = [stem for _, stem, _ in BOOK]
    for k, (part, stem, short) in enumerate(BOOK):
        title, body, heads = pages[stem]
        pv = BOOK[k - 1] if k > 0 else None
        nx = BOOK[k + 1] if k + 1 < len(BOOK) else None
        pn = ""
        if pv:
            pn += f'<a class="prev" rel="prev" href="{pv[1]}.html"><span>Previous</span>{html.escape(pv[2])}</a>'
        if nx:
            pn += f'<a class="next" rel="next" href="{nx[1]}.html"><span>Next</span>{html.escape(nx[2])}</a>'
        out = TEMPLATE.format(title=html.escape(plain(title)), stem=stem, sidebar=sidebar(stem, heads_by_page),
                              part=html.escape(part), body=body, prevnext=pn, onpage=onpage(heads))
        out = out.replace("C-DAWN finale study book · C-DAWN finale study book", "C-DAWN finale study book")
        (ROOT / f"{stem}.html").write_text(out, encoding="utf-8")
        # search index: one entry per h2 / h3 / question, with the text up to the next heading of any kind
        parts = re.split(r'(?=<h[23] id=")|(?=<details class="qa" id=")', body)
        for chunk in parts:
            m = re.match(r'<h[23] id="([^"]+)">(.*?)</h[23]>', chunk, flags=re.S) or \
                re.match(r'<details class="qa" id="([^"]+)"><summary>(.*?)</summary>', chunk, flags=re.S)
            if not m:
                continue
            index.append({"p": f"{stem}.html", "a": m.group(1), "c": short,
                          "t": plain(m.group(2)).lstrip("#").strip(), "x": plain(chunk)[:1600]})
    js = "window.BOOK_INDEX=" + json.dumps(index, ensure_ascii=False, separators=(",", ":")) + ";\n" + \
         "window.BOOK_ORDER=" + json.dumps([f"{s}.html" for s in order]) + ";\n"
    (ROOT / "assets" / "search-index.js").write_text(js, encoding="utf-8")
    print(f"built {len(BOOK)} pages, {len(index)} search entries")


if __name__ == "__main__":
    build()
