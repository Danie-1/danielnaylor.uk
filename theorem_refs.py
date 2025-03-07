import xml.etree.ElementTree as etree

from markdown import Extension, Markdown
from markdown.inlinepatterns import InlineProcessor


class RefsInlineProcessor(InlineProcessor):
    def handleMatch(self, m, data):
        el = etree.Element("a", {"href": f"#result{m.group(2)}"})
        el.text = self.md._result_refs[m.group(2)][m.group(1)]
        return el, m.start(0), m.end(0)


class TheoremRefsExtension(Extension):
    def extendMarkdown(self, md: Markdown) -> None:
        md.inlinePatterns.register(
            RefsInlineProcessor(r"@(ref|cref|nameref):(\S+)", md), "theorem-refs", 1000
        )


def makeExtension(*args, **kwargs):
    return TheoremRefsExtension(*args, **kwargs)
