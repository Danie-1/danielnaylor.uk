import re
import xml.etree.ElementTree as etree

from markdown import Extension, Markdown
from markdown.inlinepatterns import InlineProcessor


class EqrefInlineProcessor(InlineProcessor):
    def handleMatch(
        self, m: re.Match[str], data: str
    ) -> tuple[etree.Element, int, int]:
        el = etree.Element(
            "a",
            {
                "class": "arithmatex eqref-anchor",
                "onmouseover": "createPreview(this)",
                "href": f"#mjx-eqn:{m.group(1)}",
            },
        )
        el.text = f"\\eqref{{{m.group(1)}}}"
        return el, m.start(0), m.end(0)


class EqrefExtension(Extension):
    def extendMarkdown(self, md: Markdown):
        md.inlinePatterns.register(
            EqrefInlineProcessor(r"@eqref:(\w+)", md),
            "eqref-inline",
            200,
        )


def makeExtension(*args, **kwargs):
    return EqrefExtension(*args, **kwargs)
