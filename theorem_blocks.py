import re
import xml.etree.ElementTree as etree
from typing import Protocol

from markdown import Markdown
from markdown.inlinepatterns import InlineProcessor
from markdown.postprocessors import Postprocessor
from markdown.preprocessors import Preprocessor
from pymdownx.blocks import BlocksExtension
from pymdownx.blocks.block import Block, type_any, type_string_in

from weakref import WeakKeyDictionary


global refs
refs: WeakKeyDictionary[Markdown, dict] = WeakKeyDictionary()


class NumberCounter(Protocol):
    def get(self) -> str: ...

    def increment(self) -> None: ...


class ResettableCounter(NumberCounter, Protocol):
    def reset(self) -> None: ...


class ParentCounter:
    def __init__(self) -> None:
        self.count = 0
        self.children = []

    def register_child(self, child: ResettableCounter) -> None:
        self.children.append(child)

    def get(self) -> str:
        return str(self.count)

    def reset_children(self) -> None:
        for child in self.children:
            child.reset()

    def increment(self) -> None:
        self.count += 1
        self.reset_children()

    def reset(self) -> None:
        self.count = 0
        self.reset_children()


class ChildCounter:
    def __init__(self, parent: ParentCounter | None) -> None:
        self.parent = parent
        self.counter = ParentCounter()
        if parent:
            parent.register_child(self)

    def register_child(self, child: ResettableCounter) -> None:
        self.counter.register_child(child)

    def get(self) -> str:
        if self.parent:
            return f"{self.parent.get()}.{self.counter.get()}"
        else:
            return self.counter.get()

    def increment(self) -> None:
        self.counter.increment()

    def reset(self) -> None:
        self.counter.reset()


class Numbering(Preprocessor):
    """Number sections, subsections and results."""

    def run(self, lines):
        section_counter = ParentCounter()
        subsection_counter = ChildCounter(section_counter)
        result_counter = ChildCounter(section_counter)
        new_lines = []
        for line in lines:
            if re.match("# ", line):
                if line.startswith("# *"):
                    line = "# " + line[3:].strip()
                else:
                    section_counter.increment()
                    line = f"# {section_counter.get()} {line[2:]}"
                    line += f" {{ #section{section_counter.get()} }}"
                new_lines.append(line)
            elif re.match("## ", line):
                if line.startswith("## *"):
                    line = "## " + line[4:].strip()
                else:
                    subsection_counter.increment()
                    line = f"## {subsection_counter.get()} {line[3:]}"
                    line += f" {{ #subsection{subsection_counter.get()} }}"
                new_lines.append(line)
            elif re.match(f"/// (result|{'|'.join(RESULT_TYPES)})", line):
                new_lines.append(line)
                result_counter.increment()
                new_lines.append(f"    customnumber: '{result_counter.get()}'")
            else:
                new_lines.append(line)
        return new_lines


class EquationPadding(Preprocessor):
    """Add blank lines before and after equations so that arithmatex detects them."""

    def run(self, lines):
        new_lines = []
        in_equation = False
        for line in lines:
            if line.strip() == "$$":
                if not in_equation:
                    new_lines.append(re.match(r"\s*", line).group(0))
                in_equation = not in_equation
                new_lines.append(line)
                if not in_equation:
                    new_lines.append(re.match(r"\s*", line).group(0))
                continue
            if line.strip() in ("\\[", "\\begin{align*}"):
                new_lines.append(re.match(r"\s*", line).group(0))
            new_lines.append(line)
            if line.strip() in ("\\]", "\\end{align*}"):
                new_lines.append(re.match(r"\s*", line).group(0))
        return new_lines


class HeadingDepthIncrease(Preprocessor):
    """Decrease heading sizes."""

    def run(self, lines):
        new_lines = []
        for line in lines:
            if re.match("#+ ", line):
                line = f"#{line}"
            new_lines.append(line)
        return new_lines


RESULT_TYPES = {
    "corollary",
    "lemma",
    "proposition",
    "theorem",
    "example",
    "note",
    "remark",
    "definition",
    "notation",
    "warning",
    "conjecture",
}


class ResultBlock(Block):
    NAME = "result"
    ARGUMENT = None
    OPTIONS = {
        "type": ["theorem", type_string_in(RESULT_TYPES)],
        "label": [None, type_any],
        "customnumber": [None, type_any],
    }

    def result_type(self) -> str:
        return self.options["type"].title()

    def get_number(self) -> str:
        return str(self.options["customnumber"])

    def title(self) -> str:
        name = f" ({self.argument})" if self.argument else ""
        return f"{self.result_type()} {self.get_number()}{name}"

    def on_create(self, parent: etree.Element) -> etree.Element:  # pyright: ignore
        if not self.options["customnumber"]:
            self.md._result_count += 1
            self.options["customnumber"] = str(self.md._result_count)
        id = f"result{self.get_number()}"
        info_dict = {
            "cref": f"{self.result_type()} {self.get_number()}",
            "nameref": self.argument if self.argument else "NO NAME",
            "ref": self.get_number(),
            "fullref": self.title(),
            "id": id,
        }
        refs[self.md][self.get_number()] = info_dict
        if self.options["label"]:
            for label in str(self.options["label"]).split(","):
                refs[self.md][label.strip()] = info_dict
        return etree.SubElement(
            parent,
            "div",
            {
                "class": "result-box " + self.options["type"],
                "id": id,
            },
        )

    def on_end(self, block: etree.Element) -> etree.Element:  # pyright: ignore
        first_child = block.find("./*[1]")
        assert isinstance(first_child, etree.Element)
        title = etree.Element("b", {"class": "result-title"})
        title.text = f"{self.title()}. "
        first_child.insert(0, title)
        title.tail = first_child.text
        first_child.text = None
        return block

    def on_init(self) -> None:
        if self.md not in refs:
            refs[self.md] = {}
        if getattr(self.md, "_result_count", None) is None:
            self.md._result_count = 0


class ProofBlock(Block):
    NAME = "proof"
    ARGUMENT = None
    OPTIONS = {}

    def on_create(self, parent: etree.Element) -> etree.Element:  # pyright: ignore
        return etree.SubElement(parent, "div", {"class": "proof"})

    def on_end(self, block: etree.Element) -> etree.Element:  # pyright: ignore
        title = etree.Element("i", {"class": "proof-title"})
        title.text = self.argument + ". " if self.argument else "Proof. "

        first_child = block.find("./*[1]")
        assert isinstance(
            first_child, etree.Element
        ), "Proof block should be non-empty!"
        if first_child.tag == "p":
            first_child.insert(0, title)
            if not first_child.text:
                first_child.text = ""
            title.tail = first_child.text + '<span class="qed-space"></span>'
            first_child.text = None
        else:
            title_paragraph = etree.Element("p")
            title_paragraph.insert(0, title)
            block.insert(0, title_paragraph)
            # if not block.text:
            #     block.text = ""
            # title_paragraph.tail = block.text
            # block.text = None
        return block


class RefsInlineProcessor(InlineProcessor):
    def handleMatch(
        self, m: re.Match[str], data: str
    ) -> tuple[etree.Element, int, int]:
        if m.group(2) in refs[self.md]:
            info_dict = refs[self.md][m.group(2)]
            el = etree.Element(
                "a",
                {
                    "href": "#" + info_dict["id"],
                    "class": "result-anchor",
                    "onmouseover": "createPreview(this)",
                },
            )
            el.text = info_dict[m.group(1)]
        else:
            el = etree.Element("a", {"href": "#??", "title": "Link not found."})
            el.text = "??"
        return el, m.start(0), m.end(0)


class RefsPostProcessor(Postprocessor):
    def run(self, text: str) -> str:
        def handle_match(match: re.Match[str]) -> str:
            if match.group(2) in refs[self.md]:
                info_dict = refs[self.md][match.group(2)]
                return (
                    "}\\class{add-onmouseover}{\\href{#"
                    + info_dict["id"]
                    + "}{\\text{"
                    + info_dict[match.group(1)]
                    + "}}}\\text{"
                )
            else:
                return '<mstyle href="#??" title="Link not found.">??</mstyle>'

        text = re.sub(r"@(ref|cref|nameref|fullref):{([^}]+)}", handle_match, text)
        text = re.sub(r"@(ref|cref|nameref|fullref):(\w+)", handle_match, text)
        return text


def create_result_block_type(name: str) -> type[Block]:
    class NamedResultBlock(ResultBlock):
        NAME = name
        OPTIONS = ResultBlock.OPTIONS.copy()

        def on_create(self, parent: etree.Element) -> etree.Element:
            self.options["type"] = self.NAME
            return super().on_create(parent)

    del NamedResultBlock.OPTIONS["type"]
    return NamedResultBlock


class TheoremBlocksExtension(BlocksExtension):
    def extendMarkdownBlocks(self, md: Markdown, block_mgr):
        for name in RESULT_TYPES:
            block_mgr.register(create_result_block_type(name), self.getConfigs())
        block_mgr.register(ResultBlock, self.getConfigs())
        block_mgr.register(ProofBlock, self.getConfigs())
        md.inlinePatterns.register(
            RefsInlineProcessor(r"@(ref|cref|nameref|fullref):{([^}]+)}", md),
            "theorem-refs-brackets",
            20,
        )
        md.inlinePatterns.register(
            RefsInlineProcessor(r"@(ref|cref|nameref|fullref):(\w+)", md),
            "theorem-refs",
            10,
        )
        md.preprocessors.register(HeadingDepthIncrease(), "heading-depth", 0)
        md.preprocessors.register(Numbering(), "section-result-numbering", 10)
        md.preprocessors.register(EquationPadding(), "equation-padding", 100)
        md.postprocessors.register(RefsPostProcessor(md), "refs-postprocessor", 10)


def makeExtension(*args, **kwargs):
    return TheoremBlocksExtension(*args, **kwargs)
