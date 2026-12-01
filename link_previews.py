"""Previews for links in the HTML notes.

A link like ``CTse1.html#x3-2004r3`` points at an anchor on a page. The
preview is the block that anchor belongs to: the coloured theorem/definition
box, or otherwise the paragraph (or list item, ...) around it.
"""

import functools
import html
import pickle
import re
from pathlib import Path

from bs4 import BeautifulSoup, Tag

BLOCKS = ["p", "li", "div", "table", "figure", "dl", "blockquote"]
HEADINGS = ["h1", "h2", "h3", "h4", "h5", "h6"]

# MathJax only includes CSS for the characters a page uses, so a preview of a
# block from another page has to bring the rules for its characters along.
MJX_CHAR_RULE = re.compile(r"(mjx-c\.mjx-c[\w.-]*)::before\s*\{[^}]*\}")


@functools.lru_cache(maxsize=8)
def _load_page(path: Path, mtime: float) -> tuple[BeautifulSoup, dict[str, str]]:
    """A page's content and MathJax character rules. Cached until it changes."""
    with open(path, "rb") as f:
        page = pickle.load(f)
    char_rules = {m[1]: m[0] for m in MJX_CHAR_RULE.finditer(page["head"])}
    return BeautifulSoup(page["content"], "html.parser"), char_rules


def _find_block(anchor: Tag) -> Tag | None:
    if anchor.find_parent(HEADINGS):
        return None  # a link to a section: no useful preview
    box = anchor.find_parent("div", class_="colouredbox")
    box = box or anchor.find_parent("div", class_="newtheorem")
    if box:
        return box
    # (A labelled line of a displayed align may not be inside any block.)
    block = anchor.find_parent(BLOCKS) or anchor.find_parent("mjx-container")
    # Glossary anchors often sit in an empty <p> just before the paragraph
    # that defines the term.
    while block is not None and not block.get_text(strip=True):
        block = block.find_next_sibling()
    if block is None or block.name in HEADINGS:
        return None
    return block


def _section_title(block: Tag) -> str:
    """The section ``block`` is in, e.g. "§2 The Yoneda Lemma"."""
    heading = block.find_previous(HEADINGS)
    if heading is None:
        return ""
    title = " ".join(heading.get_text().split())
    return "§" + title if heading.find(class_="titlemark") else title


def get_preview(folder: Path, page: str, anchor_id: str) -> str | None:
    """HTML fragment previewing ``page#anchor_id`` from a HTML_paginated folder."""
    path = folder / f"{page}_processed"
    if not path.is_file():
        return None
    soup, char_rules = _load_page(path, path.stat().st_mtime)
    anchor = soup.find(id=anchor_id)
    block = anchor and _find_block(anchor)
    if not block:
        return None

    preview = BeautifulSoup(str(block), "html.parser")  # a copy we can edit
    # In a long statement with parts (a), (b), ..., mark the part linked to.
    target = preview.find(id=anchor_id)
    if block.name != "li" and target and (item := target.find_parent("li")):
        item["data-preview-target"] = ""
    for tag in preview.find_all(id=True):
        del tag["id"]  # they would clash with the ids of the page showing it
    for tag in preview.find_all(href=re.compile("^#")):
        tag["href"] = page + tag["href"]  # keep same-page links pointing here

    chars = {"mjx-c." + ".".join(c.get("class", [])) for c in preview.find_all("mjx-c")}
    css = "\n".join(char_rules[c] for c in sorted(chars) if c in char_rules)
    section = html.escape(_section_title(block))
    return (
        f'<div class="lp-content" data-section="{section}">'
        f"<style>{css}</style>{preview}</div>"
    )
