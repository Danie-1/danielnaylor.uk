import re

from markdown import Extension, Markdown
from markdown.preprocessors import Preprocessor


class StripComments(Preprocessor):
    """Remove obsidian style comments (eg %%this is a comment%%)."""

    def run(self, lines):
        text = "\n".join(lines)
        text = re.sub(r"%%.*?%%", "", text, flags=re.DOTALL)
        return text.split("\n")


class PercentCommentsExtension(Extension):
    def extendMarkdown(self, md: Markdown):
        md.preprocessors.register(StripComments(), "percent-comments", 1000)


def makeExtension(*args, **kwargs):
    return PercentCommentsExtension(*args, **kwargs)
