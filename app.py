import functools
import os
import re
import pickle
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, Response, abort, redirect, render_template, send_file, url_for
from flask_bootstrap import Bootstrap5
from flask_flatpages import FlatPages, pygmented_markdown, pygments_style_defs
import jinja2
from markupsafe import Markup

from generate_webpage import (
    BASE_FOLDER,
    get_course_from_alias,
    get_course_from_course_code,
    get_years,
    part_to_year_number,
    term_name_to_number,
)
from html_fixing import fix_paginated_html
from source_items import Item

app = Flask(__name__)
Bootstrap5(app)
app.config["FLATPAGES_ROOT"] = "blog"
app.config["FLATPAGES_EXTENSION"] = [".md"]
app.config["FLATPAGES_MARKDOWN_EXTENSIONS"] = [
    "codehilite",
    "pymdownx.inlinehilite",
    "pymdownx.arithmatex",
]
app.config["FLATPAGES_EXTENSION_CONFIGS"] = {
    "codehilite": {"pygments_style": "gruvbox-dark", "css_class": "codehilite display"},
    "pymdownx.inlinehilite": {"css_class": "codehilite inline"},
    "pymdownx.arithmatex": {"generic": True},
}
pages = FlatPages(app)


@app.template_filter("md")
def markdown_filter(markdown: str) -> str:
    return Markup(pygmented_markdown(markdown, pages))


@app.template_filter("title")
def title_filter(markdown: str) -> str:
    return markdown_filter(markdown_filter(markdown))[3:-4]


def html_url_to_file_url(year: str, term: str, course: str) -> Path | None:
    if not (part := part_to_year_number(year)):
        return None
    if not (term_name := term_name_to_number(term)):
        return None
    return BASE_FOLDER / part / term_name / course


@app.route("/notes/<year>/<term>/<course>/<pdf_file>.pdf")
def notes_pdf(year: str, term: str, course: str, pdf_file: str):
    if not (folder := html_url_to_file_url(year, term, course)):
        return abort(404)
    file = folder / f"{pdf_file}.pdf"
    if not file.exists():
        return abort(404)
    return send_file(file)


@app.route("/notes/<year>/<term>/<course_code>/sources/", defaults={"file_path": ""})
@app.route("/notes/<year>/<term>/<course_code>/sources/<path:file_path>")
def notes_sources(year: str, term: str, course_code: str, file_path: str):
    if not (folder := html_url_to_file_url(year, term, course_code)):
        return abort(404)
    if not (course := get_course_from_course_code(course_code)):
        return abort(404)
    file = folder / file_path
    if file.is_dir():
        if not file_path.endswith("/") and not file_path == "":
            return redirect(
                url_for(
                    "notes_sources",
                    year=year,
                    term=term,
                    course_code=course_code,
                    file_path=file_path + "/",
                )
            )
        term_folder = folder.parent
        relative_path = os.path.relpath(file, term_folder)
        base_url = url_for(
            "notes_sources", year=year, term=term, course_code=course_code
        )
        url_extra = ""
        breadcrumbs = [
            (
                p,
                base_url
                + (url_extra := url_extra + (f"{p}/" if p != course_code else "")),
            )
            for p in relative_path.split("/")
        ]
        return render_template(
            "sources_dir.html",
            course_name=course.course_name,
            folder_name=f"{course_code}/{file_path}",
            items=sorted(Item(i) for i in file.glob("*")),
            breadcrumbs=breadcrumbs,
        )
    if file_path.endswith("/"):
        return redirect(
            url_for(
                "notes_sources",
                year=year,
                term=term,
                course_code=course_code,
                file_path=file_path.rstrip("/"),
            )
        )
    base, ext = os.path.splitext(file.name)
    if ext in (".tex", ".html", ".css", ".txt", ".4ht") or base in (
        ".ignore",
        "htmlyes",
    ):
        return send_file(file, mimetype="text/plain")
    return send_file(file)


@app.route("/notes/<year>/<term>/<course>/<path:html_file>")
def notes_html(year: str, term: str, course: str, html_file: str):
    if html_file == f"{course}.html":
        html_file = f"{course}_final.html"
    if not (folder := html_url_to_file_url(year, term, course)):
        return abort(404)
    file = folder / f"HTML/{html_file}"
    if not file.exists():
        return abort(404)
    return send_file(file)


@app.route("/notes/<year>/<term>/<course>/HTML/<path:html_file>")
def notes_html_paginated(year: str, term: str, course: str, html_file: str):
    if not (folder := html_url_to_file_url(year, term, course)):
        return abort(404)
    file_processed = folder / f"HTML_paginated/{html_file}_processed"
    if file_processed.exists():
        with open(file_processed, "rb") as f:
            data = pickle.load(f)
            return render_template("notes_paginated.html", course_code=course, **data)
    file = folder / f"HTML_paginated/{html_file}"
    if not file.exists():
        return abort(404)
    if html_file.endswith("css"):
        replacements = [
            (r"body {([^}]*)}", ""),
            (r"@media \(prefers-color-scheme: dark\) {[^}]*}", ""),
        ]
        css = f"#pagecontent {{ {file.read_text()} }}"
        for pattern, replacement in replacements:
            css = re.sub(pattern, replacement, css)
        return Response(css, mimetype="text/css")
    if not html_file.endswith("html"):
        return send_file(file)
    content = file.read_text()
    return fix_paginated_html(course, content)


@app.route("/<alias>")
def course_redirect(alias: str):
    if not (course := get_course_from_alias(alias)):
        return abort(404)
    return redirect(course.pdf_url())


@app.route("/<alias>.html")
def course_html_redirect(alias: str):
    if not (course := get_course_from_alias(alias)):
        return abort(404)
    return redirect(course.html_url())


@app.route("/notes/<course_code>.apkg")
def flashcards(course_code: str):
    if not get_course_from_course_code(course_code):
        return abort(404)
    return send_file(BASE_FOLDER / f"{course_code}.apkg")


@app.route("/notes/")
def notes_home():
    term_list = [term for year in get_years() for term in year.get_terms()]
    return render_template("notes_home.html", terms=term_list)


@app.route("/blog/")
def blog_home():
    blog_posts = (p for p in pages if "published" in p.meta)
    latest = sorted(blog_posts, reverse=True, key=lambda p: p.meta["published"])
    return render_template("blog_home.html", posts=latest[:10])


@app.route("/blog/tags/<tag>")
def blog_tags(tag: str):
    blog_posts = (
        p
        for p in pages
        if "published" in p.meta
        and p.meta.get("tags")
        and tag.replace("-", " ") in p.meta["tags"].split(", ")
    )
    matching = sorted(blog_posts, reverse=True, key=lambda p: p.meta["published"])
    return render_template("blog_tags.html", posts=matching, tag=tag.replace("-", " "))


@app.route("/blog/<path:path>")
def blog_page(path: str):
    post = pages.get_or_404(path)
    template = post.meta.get("template", "blog_page.html")
    return render_template(template, post=post)


@app.route("/pygments.css")
def pygments_css():
    light_mode_styles = (
        pygments_style_defs("stata-light")
        + ".codehilite { background: var(--bs-secondary-bg); }"
    )
    dark_mode_styles = (
        pygments_style_defs("github-dark")
        + ".codehilite { background: var(--bs-dark-bg-subtle); }"
    )
    styles = f'{light_mode_styles}\n\n[data-bs-theme="dark"] {{\n{dark_mode_styles}\n}}'
    return styles, 200, {"Content-Type": "text/css"}


@app.route("/")
def home():
    return render_template("home.html")


@app.errorhandler(404)
def error_404(error):
    return render_template("404.html")


@app.errorhandler(500)
def erorr_500(error):
    return render_template("500.html")


if __name__ == "__main__":
    load_dotenv()
    debug = os.environ.get("FLASK_DEBUG") is not None
    app.run(port=5005, debug=debug)
