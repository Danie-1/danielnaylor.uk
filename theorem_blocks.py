import xml.etree.ElementTree as etree

from markdown import Markdown

from pymdownx.blocks import BlocksExtension
from pymdownx.blocks.block import Block, type_string, type_string_in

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
        "label": [None, type_string],
    }

    def result_type(self) -> str:
        return self.options["type"].title()

    def count(self) -> int:
        return self.md._result_count

    def title(self) -> str:
        name = f" ({self.argument})" if self.argument else ""
        return f"{self.result_type()}{self.count()}{name}"

    def on_create(self, parent: etree.Element) -> etree.Element:  # pyright: ignore
        self.md._result_count += 1
        self.md._result_refs[str(self.md._result_count)] = {
            "cref": f"{self.result_type()} {self.md._result_count}",
            "nameref": self.argument if self.argument else "NO NAME",
            "ref": self.title(),
        }
        return etree.SubElement(
            parent,
            "div",
            {
                "class": "result-box " + self.options["type"],
                "id": f"result{self.md._result_count}",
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
        if getattr(self.md, "_result_refs", None) is None:
            self.md._result_count = 0
            self.md._result_refs = {}


class ProofBlock(Block):
    NAME = "proof"
    ARGUMENT = None
    OPTIONS = {}

    def on_create(self, parent: etree.Element) -> etree.Element:  # pyright: ignore
        return etree.SubElement(parent, "div", {"class": "proof"})

    def on_end(self, block: etree.Element) -> etree.Element:  # pyright: ignore
        first_child = block.find("./*[1]")
        assert isinstance(first_child, etree.Element)
        title = etree.Element("i", {"class": "proof-title"})
        title.text = self.argument or "Proof. "
        first_child.insert(0, title)
        title.tail = first_child.text + '<span class="qed-space"></span>'
        first_child.text = None
        return block


class TheoremBlocksExtension(BlocksExtension):
    def extendMarkdownBlocks(self, md, block_mgr):
        block_mgr.register(ResultBlock, self.getConfigs())
        block_mgr.register(ProofBlock, self.getConfigs())


def makeExtension(*args, **kwargs):
    return TheoremBlocksExtension(*args, **kwargs)
