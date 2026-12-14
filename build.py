"""Build the static academic homepage with the Python standard library."""
import json
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
PAGES = {
    "index.html": ("Home", "home.html"),
    "cv.html": ("CV", "cv.html"),
    "publications.html": ("Publications", "publications.html"),
    "collaborations.html": ("Publications", "publications.html"),
}
NAVIGATION = ("index.html", "cv.html")


def template(name):
    return Template((ROOT / "templates" / name).read_text(encoding="utf-8"))


def render_paper(paper, *, show_figure=True):
    links = paper.get("links", {})
    buttons = " ".join(
        f'<a href="{escape(links[label])}" aria-label="{label} for {escape(paper["title"])}">{label}</a>'
        for label in ("paper", "code", "website") if links.get(label)
    )
    resources = f'<p class="resources">{buttons}</p>' if buttons else ""
    figure = ""
    if show_figure and paper.get("image"):
        target = paper.get("image_source", paper["image"])
        figure = f"""
  <a class="paper-figure" href="{escape(target)}" aria-label="View figure for {escape(paper['title'])}">
    <img src="{escape(paper['image'])}" loading="lazy" alt="{escape(paper['image_alt'])}">
  </a>"""
    if paper.get("status") == "Manuscript":
        return f"""
<article class="paper">{figure}
  <div class="paper-details">
    <h3>{escape(paper['title'])}</h3>
    <p class="venue"><em>{escape(paper['status'])}</em></p>{resources}
  </div>
</article>"""
    co_first_authors = paper.get("co_first_authors", [])
    authors = []
    for name in paper["authors"]:
        label = escape(name)
        if name == "Zhefeng Cao":
            label = f"<strong>{label}</strong>"
        if name in co_first_authors:
            label += "<sup>*</sup>"
        authors.append(label)
    return f"""
<article class="paper">{figure}
  <div class="paper-details">
    <h3>{escape(paper['title'])}</h3>
    <p>{", ".join(authors)}</p>
    <p class="venue"><cite>{escape(paper['venue'])}</cite>, <time datetime="{escape(paper['date'])}">{escape(paper['date'][:4])}</time></p>
    {resources}
  </div>
</article>"""


def build():
    records = json.loads((ROOT / "publications.json").read_text(encoding="utf-8"))
    records.sort(key=lambda p: (p.get("pinned", False), p.get("date", "")), reverse=True)
    visible = [paper for paper in records if not paper.get("hidden")]
    papers = "\n".join(render_paper(paper) for paper in visible)
    cv_papers = "\n".join(render_paper(paper, show_figure=False) for paper in visible)
    layout = template("layout.html")
    for filename, (label, source) in PAGES.items():
        links = []
        for target in NAVIGATION:
            active = ' aria-current="page"' if target == filename else ""
            links.append(f'<a href="{target}"{active}>{PAGES[target][0]}</a>')
        page = layout.substitute(title=label, navigation=" ".join(links),
                                 content=template(source).substitute(papers=papers, cv_papers=cv_papers))
        (ROOT / "docs" / filename).write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
