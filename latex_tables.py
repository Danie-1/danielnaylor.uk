import html
from markdown import Markdown
from pymdownx.blocks import BlocksExtension, etree
from pymdownx.blocks.block import Block


def get_rows(lines: list[str]) -> list[list[str]]:
    rows = []
    row = []
    for line in lines:
        if line.strip() == "\\hline":
            rows.append(["\\hline"])
        elif line.strip() == "\\\\":
            rows.append(row)
            row = []
        else:
            row.append(line)
    if row:
        rows.append(row)
    return rows


def get_entries(row: list[str]) -> list[str]:
    output = []
    entry: list[str] = []
    for piece in row:
        if piece.strip() == "&":
            output.append("\n".join(entry))
            entry = []
        else:
            entry.append(piece.lstrip())
    if entry:
        output.append("\n".join(entry))
    return output


def get_number_of_columns(specification: str) -> int:
    return sum(1 for c in specification if c == "c")


def get_bar_indices(specification: str) -> list[int]:
    output = []
    count = 0
    for char in specification:
        if char == "c":
            count += 1
        elif char == "|":
            output.append(count)
        else:
            raise NotImplementedError()
    return output


class TableBlock(Block):
    md: Markdown

    NAME = "table"
    ARGUMENT = True
    OPTIONS = {}

    def on_markdown(self) -> str:  # pyright: ignore
        return "raw"

    def on_create(self, parent: etree.Element) -> etree.Element:  # pyright: ignore
        number_of_columns = get_number_of_columns(self.argument)
        container = etree.SubElement(parent, "div", {"class": "table-block-container"})
        return etree.SubElement(
            container,
            "div",
            {
                "class": "table-block",
                "style": "grid-template-columns: "
                + " ".join(["max-content"] * number_of_columns)
                + ";",
            },
        )

    def on_end(self, block: etree.Element) -> etree.Element:  # pyright: ignore
        number_of_columns = get_number_of_columns(self.argument)
        block_text = block.text
        block.text = ""
        assert block_text
        lines = [line for line in block_text.splitlines() if line.strip()]
        bar_indices = get_bar_indices(self.argument)
        top_border = False
        rows = get_rows(lines)
        for row_index, row in enumerate(rows):
            if row == ["\\hline"]:
                top_border = True
                continue
            for index, entry in enumerate(get_entries(row)):
                class_ = "table-item"
                if index in bar_indices:
                    class_ += " table-item-border-left"
                if index + 1 in bar_indices and index + 1 == number_of_columns:
                    class_ += " table-item-border-right"
                if top_border:
                    class_ += " table-item-border-top"
                if rows[-1] == ["\\hline"] and row_index + 2 == len(rows):
                    class_ += " table-item-border-bottom"
                element = etree.SubElement(
                    block, "span", {"grid-column-start": str(index + 1), "class": class_}
                )
                element.text = entry
            top_border = False
        return block


class TableBlocksExtension(BlocksExtension):
    def extendMarkdownBlocks(self, md: Markdown, block_mgr):
        block_mgr.register(TableBlock, self.getConfigs())


def makeExtension(*args, **kwargs):
    return TableBlocksExtension(*args, **kwargs)
