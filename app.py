import html
import os
import pickle
import re
from pathlib import Path

from dotenv import load_dotenv
from flask import (
    Flask,
    Response,
    abort,
    redirect,
    render_template,
    request,
    send_file,
    url_for,
)
from flask_bootstrap import Bootstrap5
from flask_flatpages import FlatPages, pygmented_markdown, pygments_style_defs
from flask_wtf import FlaskForm
from markupsafe import Markup
from tortoise import Tortoise, run_async
from wtforms import HiddenField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired

import blog_comments
from blog_comments import Comment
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
    "bib",
    "eqref",
    "latex_tables",
    "markdown_percent_comments",
    "markdown.extensions.attr_list",
    "markdown.extensions.footnotes",
    "markdown.extensions.smarty",
    "pymdownx.arithmatex",
    "pymdownx.fancylists",
    "pymdownx.highlight",
    "pymdownx.inlinehilite",
    "pymdownx.snippets",
    "pymdownx.striphtml",
    "pymdownx.superfences",
    "theorem_blocks",
    "obsidian_style_caret_anchor",
    "obsidian_callouts",
]
app.config["FLATPAGES_EXTENSION_CONFIGS"] = {
    "codehilite": {"pygments_style": "gruvbox-dark", "css_class": "codehilite display"},
    "pymdownx.arithmatex": {"generic": True},
    "pymdownx.striphtml": {
        "strip_js_on_attributes": False,
    },
}
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
app.jinja_options["enable_async"] = True
pages = FlatPages(app)


@app.template_filter("md")
def markdown_filter(markdown: str) -> str:
    return Markup(pygmented_markdown(markdown, pages))


@app.template_filter("title")
def title_filter(markdown: str) -> str:
    return markdown_filter(markdown_filter(markdown))[3:-4]


@app.template_filter("comment_body")
def comment_filter(comment: str) -> str:
    possible_delimiters = [
        [(r"\\\(", r"\\\)"), ("\\(", "\\)"), "span"],
        [(r"\\\[", r"\\\]"), ("\\[", "\\]"), "div"],
    ]
    output = html.escape(comment)
    for original, new, tag in possible_delimiters:
        output = re.sub(
            f"{original[0]}(.*){original[1]}",
            rf'<{tag} class="arithmatex">{new[0]}\1{new[1]}</{tag}>',
            output,
            flags=re.DOTALL,
        )
    return Markup(output)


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


class AddCommentForm(FlaskForm):
    name = StringField("Name", render_kw={"placeholder": "Name (optional)"})
    comment_body = TextAreaField(
        "Body",
        validators=[DataRequired()],
        render_kw={"placeholder": "Must be non-empty"},
    )
    replying_to = HiddenField(
        "Replying to", render_kw={"placeholder": "Comment ID to reply to (optional)"}
    )
    submit = SubmitField("Post")


@app.route("/blog/<path:path>", methods=["GET", "POST"])
async def blog_page(path: str):
    await Tortoise.init(config=blog_comments.TORTOISE_ORM)
    if request.method == "POST":
        author = request.form["name"] or "Anonymous"
        comment_body = request.form["comment_body"]
        replying_to = request.form["replying_to"].removeprefix("comment")
        if not replying_to:
            parent = None
        else:
            parent = await Comment.get_or_none(id=replying_to)

        comment = await Comment.create(
            author=author,
            comment_body=comment_body,
            post_path=path,
            parent=parent,
        )
        return redirect(url_for("blog_page", path=path, _anchor=f"comment{comment.id}"))

    post = pages.get_or_404(path)
    template = post.meta.get("template", "blog_page.html")
    form = AddCommentForm()
    comments = sorted(
        await Comment.filter(post_path=path).prefetch_related("parent"),
        key=lambda c: c.id,
    )
    return render_template(
        template,
        post=post,
        form=form,
        comments=comments,
    )


@app.route("/pygments.css")
def pygments_css():
    light_mode_styles = (
        pygments_style_defs("stata-light")
        + ".highlight { background: var(--bs-secondary-bg); }"
    )
    dark_mode_styles = (
        pygments_style_defs("github-dark")
        + ".highlight { background: var(--bs-dark-bg-subtle); }"
    )
    styles = f'{light_mode_styles}\n\n[data-bs-theme="dark"] {{\n{dark_mode_styles}\n}}'
    return styles.replace("codehilite", "highlight"), 200, {"Content-Type": "text/css"}


@app.route("/")
def home():
    return render_template("home.html")


@app.errorhandler(404)
def error_404(error):
    return render_template("404.html")


@app.errorhandler(500)
def erorr_500(error):
    return render_template("500.html")


async def run_app() -> None:
    await Tortoise.init(
        config=blog_comments.TORTOISE_ORM,
    )
    await Tortoise.generate_schemas()

    comment = Comment(comment_body="New Tournament")
    await comment.save()
    app.run(port=5005, debug=debug)


if __name__ == "__main__":
    load_dotenv()
    debug = os.environ.get("FLASK_DEBUG") is not None
    run_async(run_app())
