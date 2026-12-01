import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any
from urllib.request import urlopen

import yaml

AUTHOR_ID: str = "goh_m_2"
PAPERS_DIR: Path = Path(__file__).parent / "papers"
OUTPUT_FILE: Path = Path(__file__).parent / "templates" / "papers_data.json"

_ACCENT_MAP: dict[str, str] = {}
for accent_char, combining in [
    ("'", "\u0301"), ("`", "\u0300"), ('"', "\u0308"),
    ("^", "\u0302"), ("~", "\u0303"), ("c", "\u0327"),
    ("v", "\u030C"), ("r", "\u030A"), ("H", "\u030B"),
    ("k", "\u0328"), ("=", "\u0304"), (".", "\u0307"),
    ("d", "\u0323"), ("b", "\u0331"),
]:
    for base in "aehinouyAEHINOUY":
        nfc = unicodedata.normalize("NFC", base + combining)
        if len(nfc) == 1:
            _ACCENT_MAP["\\" + accent_char + base] = nfc
            _ACCENT_MAP["\\" + accent_char + "{" + base + "}"] = nfc


def fix_latex_text(text: str) -> str:
    for pattern, replacement in _ACCENT_MAP.items():
        text = text.replace(pattern, replacement)
    text = re.sub(r"\\begin{equation}", "\\[", text)
    text = re.sub(r"\\end{equation}", "\\]", text)
    text = re.sub(r"\\begin{align\*?}", "\\[", text)
    text = re.sub(r"\\end{align\*?}", "\\]", text)
    return text


def fetch_jsonp(author_id: str) -> dict[str, Any]:
    url = f"https://arxiv.org/a/{author_id}.js"
    with urlopen(url) as f:
        text = f.read().decode("utf-8")
    match = re.search(r"jsonarXivFeed\(\s*({.*?})\s*\)\s*$", text, re.DOTALL)
    if not match:
        raise ValueError("Could not parse arXiv JSONP feed")
    return json.loads(match.group(1))


def load_journal_metadata(arxiv_id: str) -> dict[str, Any] | None:
    base_id = re.sub(r"v\d+$", "", arxiv_id)
    for ext in (".yaml", ".yml"):
        file_path = PAPERS_DIR / f"{base_id}{ext}"
        if file_path.exists():
            with open(file_path) as f:
                meta = yaml.safe_load(f)
            return meta if isinstance(meta, dict) else None
    return None


def format_journal_ref(meta: dict[str, Any] | None) -> tuple[str, str]:
    if meta is None:
        return "", ""
    status = meta.get("status", "")
    journal = meta.get("journal", "")
    url = meta.get("url", "")

    if status == "submitted":
        ref = "<i>Submitted.</i>"
    elif status == "to appear":
        ref = f"<i>{journal}</i>, to appear." if journal else "<i>To appear.</i>"
    else:
        ref = f"<i>{journal}</i>." if journal else ""

    return ref, url


def fetch_papers_data(author_id: str) -> list[dict[str, Any]]:
    data = fetch_jsonp(author_id)
    papers: list[dict[str, Any]] = []
    for entry in data.get("entries", []):
        authors = entry.get("authors", "")
        filtered = [a for a in authors.split(", ") if a != "Daniel Naylor"]
        authors_display = "with " + ", ".join(filtered) if filtered else ""
        meta = load_journal_metadata(entry["id"].split("/abs/")[-1])
        journal_ref, journal_url = format_journal_ref(meta)
        papers.append(
            {
                "title": fix_latex_text(entry["title"]),
                "authors": authors,
                "authors_display": authors_display,
                "summary": fix_latex_text(entry.get("summary", "")),
                "abs_url": entry["id"],
                "html_url": entry["id"].replace("/abs/", "/html/"),
                "pdf_url": entry.get("formats", {}).get("pdf", entry["id"]),
                "comment": entry.get("comment", ""),
                "journal_ref": journal_ref,
                "journal_url": journal_url,
            }
        )
    return papers


def main() -> None:
    author_id = sys.argv[1] if len(sys.argv) > 1 else AUTHOR_ID
    papers = fetch_papers_data(author_id)
    with open(OUTPUT_FILE, "w") as f:
        json.dump(papers, f, indent=2)
    print(f"Wrote {len(papers)} papers to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
