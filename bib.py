from __future__ import annotations

import functools
import html
import re
import string
import xml.etree.ElementTree as etree
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Self

import bibtexparser
from bibtexparser.library import Entry
from bibtexparser.middlewares import LatexDecodingMiddleware
from markdown import Extension, Markdown
from markdown.blockprocessors import BlockProcessor
from markdown.inlinepatterns import InlineProcessor
from markdown.preprocessors import Preprocessor

CITATIONS_REGEX = r"@cite:(\w+)"


class RecordCitesProcessor(Preprocessor):
    def run(self, lines: list[str]) -> list[str]:
        for line in lines:
            if getattr(self.md, "_refs", None) is None:
                self.md._refs = {}
            for match in re.finditer(CITATIONS_REGEX, line):
                self.md._refs[match.group(1)] = {}
        return lines


class CiteInlineProcessor(InlineProcessor):
    def handleMatch(
        self, m: re.Match[str], data: str
    ) -> tuple[etree.Element, int, int]:
        if m.group(1) in self.md._refs and "id" in self.md._refs[m.group(1)]:
            info_dict = self.md._refs[m.group(1)]
            el = etree.Element(
                "a",
                {
                    "href": "#" + info_dict["id"],
                    "class": "cite-anchor",
                    "onmouseover": "createPreview(this)",
                },
            )
            el.text = info_dict["label"]
        else:
            el = etree.Element("a", {"href": "#??", "title": "Link not found."})
            el.text = "??"
        return el, m.start(0), m.end(0)


@dataclass
class Author:
    first_names: list[str]
    last_name: str

    @classmethod
    def from_string(cls, name: str) -> Self:
        if "," in name:
            last_name, first_names = name.split(",", 1)
        else:
            first_names, last_name = name.rsplit(",", 1)
        return cls(first_names.strip().split(), last_name)

    def format(self, /, abbreviate: bool = True, last_name_first: bool = False) -> str:
        if abbreviate:
            first_names = (f"{s[0].upper()}." for s in self.first_names)
        else:
            first_names = self.first_names
        first_names_processed = " ".join(first_names)
        if last_name_first:
            return f"{self.last_name}, {first_names_processed}"
        else:
            return f"{first_names_processed} {self.last_name}"


def add_full_stop_if_needed(text: str) -> str:
    if text[-1] not in ".,!?":
        text += "."
    return text


@functools.total_ordering
class ParsedEntry(Entry):
    def __init__(self, entry: Entry) -> None:
        super().__init__(
            entry_type=entry.entry_type,
            key=entry.key,
            fields=entry.fields,
            start_line=entry.start_line,
            raw=entry.raw,
        )

    def get_title(self) -> str:
        return self.get_field_or_none("title") or ""

    def get_authors_list(self) -> list[Author]:
        authors = self.get_field_or_none("author") or ""
        return [Author.from_string(author.strip()) for author in authors.split(" and ")]

    def format_authors(self) -> str:
        formatted_authors = [author.format() for author in self.get_authors_list()]
        if len(formatted_authors) > 1:
            return ", ".join(formatted_authors[:-1]) + " and " + formatted_authors[-1]
        return formatted_authors[0]

    def get_label(self) -> str:
        last_names = [author.last_name for author in self.get_authors_list()]
        if len(last_names) == 1:
            initials = last_names[0][:3]
        else:
            initials = "".join(last_name[0] for last_name in last_names)
        return initials + self.format_year()[-2:]

    def get_field_or_none(self, field_name: str) -> str | None:
        field = self.get(field_name)
        return html.escape(field.value) if field is not None else None

    def format_title(self) -> str:
        return (
            f"<i>{add_full_stop_if_needed(title)}</i>"
            if (title := self.get_field_or_none("title")) is not None
            else ""
        )

    def format_journal(self) -> str:
        return self.get_field_or_none("journal") or ""

    def format_page_numbering(self) -> str:
        return (
            self.get_field_or_none("pages") or self.get_field_or_none("pagetotal") or ""
        )

    def format_year(self) -> str:
        return self.get_field_or_none("year") or ""

    def format_volume(self) -> str:
        if volume := self.get_field_or_none("volume"):
            if number := self.get_field_or_none("number"):
                return f"{volume} ({number})"
            return volume
        return ""

    def format_howpublished(self) -> str:
        substitutions = [
            (r"\\url{([^}]+)}", r'<a href="\1">\1</a>'),
            (r"(https?://[^\s,]+)", r'<a href="\1">\1</a>'),
        ]
        output = self.get_field_or_none("howpublished") or ""
        for pattern, replacement in substitutions:
            output = re.sub(pattern, replacement, output)
        return output

    def format(self) -> str:
        items: list[str]
        if self.entry_type == "article":
            items = [
                self.format_journal(),
                self.format_volume(),
                self.format_page_numbering(),
                self.format_year(),
            ]
        elif self.entry_type == "misc":
            items = [
                self.format_howpublished(),
                self.format_year(),
            ]
        else:
            raise NotImplementedError()
        filtered_items = [item for item in items if item]
        return (
            self.format_authors()
            + ". "
            + self.format_title()
            + " "
            + ", ".join(filtered_items)
            + "."
        )

    def __lt__(self, other: ParsedEntry) -> bool:
        self_data = (self.get_label(), self.get_title())
        other_data = (other.get_label(), other.get_title())
        return self_data < other_data


def alphabetic(number: int) -> str:
    assert 1 <= number <= 26
    return string.ascii_lowercase[number]


class Bibliography:
    def __init__(self, bib_file: Path) -> None:
        self.bib_file = bib_file

    def _library(self) -> bibtexparser.Library:
        return bibtexparser.parse_file(
            str(self.bib_file), append_middleware=[LatexDecodingMiddleware()]
        )

    def generate_bibliography(
        self, citations: set[str] | None = None
    ) -> list[tuple[str, str, str]]:
        parsed_library = [
            ParsedEntry(entry)
            for entry in self._library().entries
            if citations is None or entry.key in citations
        ]
        parsed_library.sort()
        labels = set(entry.get_label() for entry in parsed_library)
        label_counts = Counter(labels)
        label_counter = Counter()
        output: list[tuple[str, str, str]] = []
        for entry in parsed_library:
            label = entry.get_label()
            if label_counts[label] > 1:
                label_counter[label] += 1
                label += alphabetic(label_counter[label])
            output.append((entry.key, label, entry.format()))
        return output


class PrintBibInlineProcessor(BlockProcessor):
    def test(self, parent: etree.Element, block: str) -> bool:
        return block.strip() == "[printbib]"

    def run(self, parent: etree.Element, blocks: list[str]) -> bool | None:
        blocks.pop(0)
        bibliography = Bibliography(Path("references.bib"))
        items = bibliography.generate_bibliography(self.parser.md._refs.keys())
        for id, label, _ in items:
            self.parser.md._refs[id] = {
                "id": id,
                "label": f"[{label}]",
            }
        element = etree.SubElement(parent, "dl", {"class": "bib-entries"})
        element.text = self.parser.md.htmlStash.store(
            "".join(
                f'<dt>[{label}]</dt><dd id="{id}">{text}</dd>'
                for id, label, text in items
            )
        )


class BibExtension(Extension):
    def extendMarkdown(self, md: Markdown):
        md.preprocessors.register(RecordCitesProcessor(md), "cite-record", 10)
        md.parser.blockprocessors.register(
            PrintBibInlineProcessor(md.parser), "print-bib", 50
        )
        md.inlinePatterns.register(
            CiteInlineProcessor(CITATIONS_REGEX, md), "cite-bib", 25
        )


def makeExtension(*args, **kwargs):
    return BibExtension(*args, **kwargs)
