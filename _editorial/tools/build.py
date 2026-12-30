"""Applies the book's visual design. Safe to run again at any time.

Chapters use plain markers ({{banner}}, {{story}}, ...) that this script turns
into SVG images, and Mermaid diagrams get the teal and grey theme.
Run from anywhere:  python _editorial/tools/build.py
"""
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
TEAL, INK, DARK, MID, LIGHT, PALE = "#009688", "#212121", "#616161", "#BDBDBD", "#EEEEEE", "#FAFAFA"
FONT = "Segoe UI, Helvetica Neue, Arial, sans-serif"

FOLDERS = {"T": "6 - TOOLKIT", "M": "7 - MOCK EXAM", "S": "1 - START HERE", "F": "2 - FOUNDATIONS", 1: "3 - DOMAIN 1 - PEOPLE", 2: "4 - DOMAIN 2 - PROCESS", 3: "5 - DOMAIN 3 - BUSINESS ENVIRONMENT"}
# Parts before the domains use "Chapter" numbering and have no exam weight.
PARTS = {"S": "START HERE", "F": "FOUNDATIONS", "T": "TOOLKIT", "M": "MOCK EXAM"}

DOMAINS = {1: ("I", "PEOPLE", "33%"), 2: ("II", "PROCESS", "41%"), 3: ("III", "BUSINESS ENVIRONMENT", "26%")}
CHAPTERS = [
    ("S", 1, "How to use this book", "How to use this book"),
    ("S", 2, "The exam and how to apply", "The exam and how to apply"),
    ("S", 3, "Your study plan", "Your study plan"),
    ("F", 1, "Projects and value", "Projects and value"),
    ("F", 2, "Organizations and roles", "Organizations and roles"),
    ("F", 3, "Predictive, agile and hybrid", "Predictive, agile and hybrid"),
    ("F", 4, "Principles and performance domains", "Principles and performance domains"),
    ("F", 5, "The exam mindset", "The exam mindset"),
    ("F", 6, "AI and sustainability", "AI and sustainability"),
    (1, 1, "Develop a common vision", "Develop a common vision"),
    (1, 2, "Manage conflicts", "Manage conflicts"),
    (1, 3, "Lead the project team", "Lead the project team"),
    (1, 4, "Engage stakeholders", "Engage stakeholders"),
    (1, 5, "Align stakeholder expectations", "Align stakeholder expectations"),
    (1, 6, "Manage stakeholder expectations", "Manage stakeholder expectations"),
    (1, 7, "Help ensure knowledge transfer", "Help ensure knowledge transfer"),
    (1, 8, "Plan and manage communication", "Plan and manage communication"),
    (2, 1, "Develop an integrated project management plan and plan delivery", "Develop an integrated project management plan and plan delivery"),
    (2, 2, "Develop and manage project scope", "Develop and manage project scope"),
    (2, 3, "Help ensure value-based delivery", "Help ensure value-based delivery"),
    (2, 4, "Plan and manage resources", "Plan and manage resources"),
    (2, 5, "Plan and manage procurement", "Plan and manage procurement"),
    (2, 6, "Plan and manage finance", "Plan and manage finance"),
    (2, 7, "Plan and optimize quality of products and deliverables", "Plan and optimize quality of products and deliverables"),
    (2, 8, "Plan and manage schedule", "Plan and manage schedule"),
    (2, 9, "Evaluate project status", "Evaluate project status"),
    (2, 10, "Manage project closure", "Manage project closure"),
    (3, 1, "Define and establish project governance", "Define and establish project governance"),
    (3, 2, "Plan and manage project compliance", "Plan and manage project compliance"),
    (3, 3, "Manage and control changes", "Manage and control changes"),
    (3, 4, "Remove impediments and manage issues", "Remove impediments and manage issues"),
    (3, 5, "Plan and manage risk", "Plan and manage risk"),
    (3, 6, "Continuous improvement", "Continuous improvement"),
    (3, 7, "Support organizational change", "Support organizational change"),
    (3, 8, "Evaluate external business environment changes", "Evaluate external business environment changes"),
    ("T", 1, "Formulas", "Formulas"),
    ("T", 2, "Artifacts and documents", "Artifacts and documents"),
    ("T", 3, "Agile and contracts", "Agile and contracts"),
    ("T", 4, "Glossary", "Glossary"),
    ("T", 5, "Exam day", "Exam day"),
    ("M", 1, "Instructions and score sheet", "Instructions and score sheet"),
    ("M", 2, "Questions 1 to 60", "Questions 1 to 60"),
    ("M", 3, "Questions 61 to 120", "Questions 61 to 120"),
    ("M", 4, "Questions 121 to 180", "Questions 121 to 180"),
    ("M", 5, "Answers 1 to 60", "Answers 1 to 60"),
    ("M", 6, "Answers 61 to 120", "Answers 61 to 120"),
    ("M", 7, "Answers 121 to 180", "Answers 121 to 180"),
]

SECTIONS = {  # marker: (label, fill, text colour, border)
    "story": ("STORY  |  FICTION", DARK, "#FFFFFF", DARK),
    "lesson": ("LESSON  |  EXAM CONTENT", TEAL, "#FFFFFF", TEAL),
    "after": ("STORY CONTINUED  |  FICTION", DARK, "#FFFFFF", DARK),
    "practice": ("PRACTICE QUESTIONS", "#FFFFFF", INK, TEAL),
    "answers": ("ANSWERS AND EXPLANATIONS", LIGHT, INK, MID),
    "recap": ("ONE-PAGE RECAP", INK, "#FFFFFF", INK),
}

THEME = (
    "%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial',"
    "'primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121',"
    "'secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA',"
    "'tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121',"
    "'edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%\n"
)
CLASSDEF = "    classDef key fill:#009688,stroke:#009688,color:#FFFFFF\n"


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')


def text(x, y, content, size, colour, weight=400, spacing=0):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{colour}" '
            f'font-weight="{weight}" letter-spacing="{spacing}">{content}</text>')


def heading(title):
    if len(title) <= 34:
        return text(44, 108, title, 38, "#FFFFFF", 600)
    words, first = title.split(), ""
    while words and len(first + words[0]) <= 34:
        first += words.pop(0) + " "
    return (text(44, 86, first.strip(), 30, "#FFFFFF", 600)
            + text(44, 120, " ".join(words), 30, "#FFFFFF", 600))


def slug(domain, task):
    if domain in PARTS:
        return f"p{domain.lower()}{task:02d}"
    return f"d{domain}t{task:02d}"


def unit(domain):
    return "Chapter" if domain in PARTS else "Task"


def filename(domain, task, name):
    return f"{task:02d} - {name}.md"


def build_assets():
    ASSETS.mkdir(exist_ok=True)
    for key, (label, fill, colour, border) in SECTIONS.items():
        pill = len(label) * 9 + 40
        body = (f'<rect x="0" y="17" width="900" height="2" fill="{MID}"/>'
                f'<rect x="1" y="4" width="{pill}" height="28" rx="4" fill="{fill}" stroke="{border}" stroke-width="2"/>'
                + text(16, 23, label.replace("|", "&#183;"), 13, colour, 600, 1.2))
        (ASSETS / f"{key}.svg").write_text(svg(900, 36, body, label), encoding="utf-8")
    cover = (f'<rect width="900" height="240" rx="8" fill="{INK}"/><rect width="10" height="240" fill="{TEAL}"/>'
             + text(44, 62, "CERTIFICATION STUDY BOOK", 13, MID, 600, 3)
             + text(44, 134, "PMP Zero to Hero", 54, "#FFFFFF", 600)
             + f'<rect x="44" y="158" width="64" height="4" fill="{TEAL}"/>'
             + text(44, 198, "Exam Content Outline, July 2026", 18, MID))
    (ASSETS / "cover.svg").write_text(svg(900, 240, cover, "PMP Zero to Hero"), encoding="utf-8")
    for domain, task, title, _ in CHAPTERS:
        if domain in PARTS:
            label = PARTS[domain]
        else:
            numeral, name, weight = DOMAINS[domain]
            label = f"DOMAIN {numeral}  &#183;  {name}  &#183;  {weight} OF THE EXAM"
        body = (f'<rect width="900" height="176" rx="8" fill="{INK}"/>'
                f'<rect x="0" y="0" width="10" height="176" fill="{TEAL}"/>'
                + text(44, 46, label, 13, MID, 600, 2)
                + heading(title)
                + f'<rect x="44" y="130" width="64" height="4" fill="{TEAL}"/>'
                + text(44, 158, "PMP ZERO TO HERO", 12, MID, 400, 3)
                + text(740, 122, f"{task:02d}", 92, TEAL, 700))
        (ASSETS / f"{slug(domain, task)}.svg").write_text(
            svg(900, 176, body, f"{unit(domain)} {task}: {title}"), encoding="utf-8")


def location(entry):
    domain, task, _, name = entry
    return ROOT / FOLDERS[domain] / filename(domain, task, name)


def link(entry, current):
    domain, task, title, name = entry
    folder = "" if domain == current else "../" + quote(FOLDERS[domain]) + "/"
    return f"[{unit(domain)} {task}: {title}]({folder}{quote(filename(domain, task, name))})"


def apply(path, index):
    domain, task, title, _ = CHAPTERS[index]
    page = path.read_text(encoding="utf-8")
    page = page.replace("{{banner}}", f"![{unit(domain)} {task}: {title}](../assets/{slug(domain, task)}.svg)")
    for key, (label, *_rest) in SECTIONS.items():
        page = page.replace("{{%s}}" % key, f"![{label.replace('  |  ', ' - ')}](../assets/{key}.svg)")
    nav = []
    if index > 0:
        nav.append("Previous: " + link(CHAPTERS[index - 1], domain))
    nav.append("[Contents](../README.md)")
    if index + 1 < len(CHAPTERS) and location(CHAPTERS[index + 1]).exists():
        nav.append("Next: " + link(CHAPTERS[index + 1], domain))
    block = "<!-- nav -->\n" + " | ".join(nav) + "\n<!-- /nav -->"
    if "<!-- nav -->" in page:
        page = re.sub(r"<!-- nav -->.*?<!-- /nav -->", lambda m: block, page, flags=re.S)
    else:
        page = page.replace("{{nav}}", block)

    def theme(match):
        code = match.group(1)
        if not code.startswith("%%{init"):
            code = THEME + code
        if ":::key" in code and "classDef key" not in code:
            code += CLASSDEF
        return "```mermaid\n" + code + "```"

    page = re.sub(r"```mermaid\n(.*?)```", theme, page, flags=re.S)
    path.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build_assets()
    for i, entry in enumerate(CHAPTERS):
        if location(entry).exists():
            apply(location(entry), i)
    print("design applied")
