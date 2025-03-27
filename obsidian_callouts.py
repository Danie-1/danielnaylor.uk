import re

from markdown import Extension, Markdown
from markdown.preprocessors import Preprocessor


def parse_lines(lines: list[str]) -> list[str]:
    lines = lines.copy()
    output = []
    lines.reverse()
    while lines:
        line = lines.pop()
        if match := re.match(r"(\s*)> \[!(\w+)\](?: (.+))?", line):
            indent = match.group(1)
            prefix = f"{indent}> "
            callout_type = match.group(2)
            argument = " | " + match.group(3) if match.group(3) else ""

            current_block = []
            first_line = True
            while lines and (lines[-1].startswith(prefix) or lines[-1] == f"{indent}>"):
                line = lines.pop()
                if line == f"{indent}>":
                    stripped_line = ""
                else:
                    stripped_line = line.removeprefix(prefix)
                if first_line and re.match(r"^\[.*\]$", stripped_line):
                    for option in stripped_line[1:-1].split(",, "):
                        current_block.append(f"    {option}")
                    current_block.append("")
                else:
                    if first_line:
                        current_block.append("")
                    current_block.append(stripped_line)
                first_line = False

            output += (
                [
                    indent,
                    f"{indent}/// {callout_type}{argument}",
                ]
                + [indent + line for line in parse_lines(current_block)]
                + [
                    f"{indent}///",
                    indent,
                ]
            )
        elif line.lstrip().startswith("> "):
            output.append(line)
            while lines and lines[-1].lstrip().startswith("> "):
                output.append(lines.pop())
        else:
            output.append(line)
    return output


class ParseObsidianCallouts(Preprocessor):
    """Replace Obsidian style callouts with pymdownx style blocks."""

    def run(self, lines: list[str]) -> list[str]:
        return parse_lines(lines)


SEMICOLON_BLOCK_TYPES = {"Proof": "proof"}
SEMICOLON_INDENT = ":   "


def parse_semicolon_blocks(lines: list[str]) -> list[str]:
    output = []
    in_block = False
    for line in lines:
        if in_block:
            if (
                line.startswith(SEMICOLON_INDENT)
                or line.strip() == SEMICOLON_INDENT.strip()
            ):
                output.append(line.removeprefix(SEMICOLON_INDENT))
                continue
            output += ["///", ""]
            in_block = False
        if (match := re.match(r"^(\w+):(?:\[(.*)\])?$", line)) is None:
            output.append(line)
            continue
        block_type = match.group(1)
        if block_type not in SEMICOLON_BLOCK_TYPES:
            output.append(line)
            continue
        in_block = True
        argument = match.group(2) or ""
        if argument:
            argument = " | " + argument
        output.append(f"/// {SEMICOLON_BLOCK_TYPES[block_type]}{argument}")
    return output


class ParseSemicolonBlocks(Preprocessor):
    """Replace Obsidian style callouts with pymdownx style blocks."""

    def run(self, lines: list[str]) -> list[str]:
        while (new_lines := parse_semicolon_blocks(lines)) != lines:
            lines = new_lines
        return new_lines


class ObsidianCalloutsExtension(Extension):
    def extendMarkdown(self, md: Markdown):
        md.preprocessors.register(ParseObsidianCallouts(), "parse-callouts", 101)
        md.preprocessors.register(ParseSemicolonBlocks(), "parse-semicolonblocks", 110)


def makeExtension(*args, **kwargs):
    return ObsidianCalloutsExtension(*args, **kwargs)
