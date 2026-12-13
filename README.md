# UAV-X finale study book

A study website for the C-DAWN talk at the PUSHPAK GC-1 "UAV-X: Resilient BVLOS Swarm" grand finale: the pitch slide by slide, every number explained, the system, sim-to-hardware, background, literature, regulation, a Q&A bank, limitations and a glossary.

Open `index.html` in a browser, or the published site.

## Structure

- `src/*.md`: the chapters, in a small Markdown dialect (see `build.py`).
- `build.py`: turns `src/` into the HTML pages at the top level and `assets/search-index.js`. Standard library only.
- `assets/`: style sheet, script (search, navigation, theme) and the search index.
- `img/slides/`: the deck's slides as images; `img/fig/`: figures.
- `course.html`: the original 7-day course, kept as an archive.

## Build

```
python3 build.py
```

Edit a chapter in `src/`, rebuild, and commit the source and the generated pages together.

## Keys

`/` search, `[` and `]` previous and next chapter, `t` top of page.
