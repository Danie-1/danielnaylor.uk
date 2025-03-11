import re

from markdown import Extension, Markdown
from markdown.preprocessors import Preprocessor


class ParseObsidianAnchors(Preprocessor):
    """Replace Obsidian style ^anchor-name with {#anchor-name}"""

    def run(self, lines):
        return [
            re.sub(r"   \^([a-zA-Z0-9\-]+)$", r"   { #\1 }", line) for line in lines
        ]


class ObsidianEmbeds(Preprocessor):
    """Process Obsidian embeds (e.g. ![[image.jpeg]])"""

    def run(self, lines):
        def handle_match(match: re.Match[str]) -> str:
            width = f' width="{match.group(2)}"' if match.group(1) else ""
            file = match.group(1)
            file_ext = file.rsplit(".")[-1]
            if file_ext in ("jpeg", "jpg", "png", "svg"):
                return f'<img src="{file}"{width}></img>'
            else:
                raise NotImplementedError()

        return [re.sub(r"!\[\[(.*?)(?:\|(.*?))?\]\]", handle_match, line) for line in lines]


class ObsidianAnchorsExtension(Extension):
    def extendMarkdown(self, md: Markdown):
        md.preprocessors.register(ParseObsidianAnchors(), "parse-anchors", 500)
        md.preprocessors.register(ObsidianEmbeds(), "obsidian-embeds", 500)


def makeExtension(*args, **kwargs):
    return ObsidianAnchorsExtension(*args, **kwargs)
