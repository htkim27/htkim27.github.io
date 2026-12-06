#!/usr/bin/env python3
"""Render content/drafts/profile-ko.md / profile-en.md into a bhkim_cv-styled A4 PDF via headless Chrome."""

import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT_MD = ROOT / "profile-ko.md"
OUTPUT_PDF = ROOT / "htkim_cv_ko_261206.pdf"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

SVG_ICONS = {
    "email": '<svg class="icon" viewBox="0 0 16 16" fill="currentColor"><path d="M1.5 3A1.5 1.5 0 0 0 0 4.5v7A1.5 1.5 0 0 0 1.5 13h13a1.5 1.5 0 0 0 1.5-1.5v-7A1.5 1.5 0 0 0 14.5 3h-13zm.4 1.5h12.2L8 8.7 1.9 4.5zm-.4 1.3 5.9 4.1a1 1 0 0 0 1.2 0l5.9-4.1v5.7h-13V5.8z"/></svg>',
    "github": '<svg class="icon" viewBox="0 0 16 16" fill="currentColor"><path d="M8 0C3.58 0 0 3.58 0 8a8 8 0 0 0 5.47 7.59c.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.65 7.65 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>',
    "linkedin": '<svg class="icon" viewBox="0 0 16 16" fill="currentColor"><path d="M1.15 0A1.15 1.15 0 0 0 0 1.15v13.7C0 15.48.52 16 1.15 16h13.7c.63 0 1.15-.52 1.15-1.15V1.15C16 .52 15.48 0 14.85 0H1.15zM4.94 13.5H2.56V6.17h2.38v7.33zM3.75 5.14a1.38 1.38 0 1 1 0-2.76 1.38 1.38 0 0 1 0 2.76zM13.5 13.5h-2.37V9.87c0-.87-.02-1.98-1.21-1.98-1.21 0-1.4.95-1.4 1.92v3.69H6.15V6.17h2.28v1h.03c.32-.6 1.09-1.23 2.25-1.23 2.41 0 2.85 1.58 2.85 3.64v3.92z"/></svg>',
    "link": '<svg class="icon" viewBox="0 0 16 16" fill="currentColor"><path d="M6.35 5.5H4a3 3 0 0 0 0 6h3a3 3 0 0 0 2.83-4H8.6a1.8 1.8 0 0 1-1.6 2.5H4a1.5 1.5 0 0 1 0-3h2.35V5.5zm3.3 5H12a3 3 0 0 0 0-6H9a3 3 0 0 0-2.83 4H7.4A1.8 1.8 0 0 1 9 6h3a1.5 1.5 0 0 1 0 3H9.65v1.5z"/></svg>',
    "pin": '<svg class="icon" viewBox="0 0 16 16" fill="currentColor"><path d="M8 0a5.5 5.5 0 0 0-5.5 5.5C2.5 9.6 8 16 8 16s5.5-6.4 5.5-10.5A5.5 5.5 0 0 0 8 0zm0 7.5a2 2 0 1 1 0-4 2 2 0 0 1 0 4z"/></svg>',
    "cal": '<svg class="icon" viewBox="0 0 16 16" fill="currentColor"><path d="M4.5 0v2h7V0H13v2h1.5A1.5 1.5 0 0 1 16 3.5v11a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 0 14.5v-11A1.5 1.5 0 0 1 1.5 2H3V0h1.5zM1.5 5.5v9h13v-9h-13z"/></svg>',
}


def inline_md(text: str) -> str:
    """Convert inline markdown (links, bold, italic, code, escaped *) to HTML."""
    # Escape HTML first
    text = html.escape(text)
    # Restore escaped asterisks
    text = text.replace(r"\*", "&#42;")
    # Inline code
    text = re.sub(r"`([^`]+)`", r'<code>\1</code>', text)
    # Links [label](url)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        r'<a href="\2">\1</a>',
        text,
    )
    # Bold **...**
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    # Italic *...*
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return text


def format_contact_line(line: str) -> str:
    parts = [p.strip() for p in line.split("·")]
    items = []
    for p in parts:
        lower = p.lower()
        if "mailto:" in lower or "@" in lower:
            icon = SVG_ICONS["email"]
        elif "github" in lower:
            icon = SVG_ICONS["github"]
        elif "linkedin" in lower:
            icon = SVG_ICONS["linkedin"]
        elif "http" in lower or "blog" in lower:
            icon = SVG_ICONS["link"]
        else:
            icon = SVG_ICONS["pin"]
        items.append(f'<span class="contact-item">{icon}{inline_md(p)}</span>')
    return '<div class="contact-row">' + "".join(items) + "</div>"


def format_meta_line(line: str) -> str:
    """Format '*2024.03 — Present* · Seoul, South Korea' like bhkim_cv."""
    parts = [p.strip() for p in line.split("·")]
    date_part = parts[0].strip("*")
    loc_part = parts[1] if len(parts) > 1 else ""
    out = f'<span class="meta-item">{SVG_ICONS["cal"]}{html.escape(date_part)}</span>'
    if loc_part:
        out += f'<span class="meta-item">{SVG_ICONS["pin"]}{html.escape(loc_part)}</span>'
    return f'<div class="role-meta">{out}</div>'


def parse_markdown(md_text: str) -> str:
    # Strip YAML frontmatter
    if md_text.startswith("---"):
        parts = md_text.split("---", 2)
        if len(parts) == 3:
            md_text = parts[2]

    lines = md_text.splitlines()
    html_parts: list[str] = []
    in_section = False
    list_stack: list[int] = []  # track indentation levels (0 or 1)
    open_li: list[bool] = []    # whether the current list level has an open <li>
    header_done = False

    def close_lists(to_level: int = -1):
        while list_stack and list_stack[-1] > to_level:
            if open_li and open_li[-1]:
                html_parts.append("</li>")
                open_li[-1] = False
            list_stack.pop()
            open_li.pop()
            html_parts.append("</ul>")

    for i, raw in enumerate(lines):
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped or stripped == "---":
            close_lists()
            continue

        # H1: Name & Title
        if stripped.startswith("# "):
            close_lists()
            title_text = stripped[2:].strip()
            if "·" in title_text:
                name, role = [x.strip() for x in title_text.split("·", 1)]
                html_parts.append(
                    f'<header class="cv-header">'
                    f'<h1>{html.escape(name)} <span class="title-sep">·</span> '
                    f'<span class="header-role">{html.escape(role)}</span></h1>'
                )
            else:
                html_parts.append(f'<header class="cv-header"><h1>{html.escape(title_text)}</h1>')
            continue

        # Contact line right after H1
        if not header_done and not stripped.startswith("#") and ("mailto:" in stripped or "github.com" in stripped):
            html_parts.append(format_contact_line(stripped))
            html_parts.append("</header>")
            header_done = True
            continue

        # Blockquote (optional tagline)
        if stripped.startswith("> "):
            close_lists()
            html_parts.append(f'<p class="tagline">{inline_md(stripped[2:].strip())}</p>')
            continue

        # H2: Major Section
        if stripped.startswith("## "):
            close_lists()
            if not header_done:
                html_parts.append("</header>")
                header_done = True
            if in_section:
                html_parts.append("</section>")
            sec_title = stripped[3:].strip()
            sec_slug = re.sub(r"[^a-z0-9]+", "-", sec_title.lower()).strip("-")
            html_parts.append(f'<section class="cv-section" data-section="{sec_slug}"><h2>{html.escape(sec_title.upper())}</h2>')
            in_section = True
            continue

        # H3: Company / Sub-category
        if stripped.startswith("### "):
            close_lists()
            h3_text = stripped[4:].strip()
            if "·" in h3_text:
                left, right = [x.strip() for x in h3_text.split("·", 1)]
                html_parts.append(
                    f'<div class="org-header">'
                    f'<span class="org-name">{inline_md(left)}</span>'
                    f'<span class="org-role">{inline_md(right)}</span>'
                    f"</div>"
                )
            else:
                html_parts.append(f'<h3 class="sub-cat">{inline_md(h3_text)}</h3>')
            continue

        # H4: Project Title
        if stripped.startswith("#### "):
            close_lists()
            html_parts.append(f'<h4 class="proj-title">{inline_md(stripped[5:].strip())}</h4>')
            continue

        # Date & Location line (*2024.03 — Present* · Seoul, South Korea)
        if stripped.startswith("*") and "·" in stripped and not stripped.startswith("-"):
            close_lists()
            html_parts.append(format_meta_line(stripped))
            continue

        # Bullet items
        m = re.match(r"^(\t|  +)?-\s+(.*)$", line)
        if m:
            indent = 1 if m.group(1) else 0
            content = m.group(2).strip()

            # Support "Title | *Date*" right-aligned date on top-level items
            if indent == 0 and " | *" in content and content.endswith("*"):
                left_part, right_part = content.rsplit(" | ", 1)
                rendered = (
                    f'<div class="dated-row">'
                    f'<span class="dated-left">{inline_md(left_part)}</span>'
                    f'<span class="dated-right">{inline_md(right_part)}</span>'
                    f"</div>"
                )
            else:
                rendered = inline_md(content)

            if not list_stack or indent > list_stack[-1]:
                cls = "sub-list" if indent == 1 else "main-list"
                html_parts.append(f'<ul class="{cls}">')
                list_stack.append(indent)
                open_li.append(False)
            elif indent < list_stack[-1]:
                close_lists(indent)
                if not list_stack:
                    html_parts.append('<ul class="main-list">')
                    list_stack.append(indent)
                    open_li.append(False)

            if open_li[-1]:
                html_parts.append("</li>")
            html_parts.append(f"<li>{rendered}")
            open_li[-1] = True
            continue

        # Fallback paragraph
        close_lists()
        html_parts.append(f"<p>{inline_md(stripped)}</p>")

    close_lists()
    if in_section:
        html_parts.append("</section>")
    return "\n".join(html_parts)


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;0,900;1,400&family=Noto+Sans+KR:wght@400;500;700&display=swap');

@page {
  size: A4;
  margin: 12mm 14.5mm 12mm 14.5mm;
}

* {
  box-sizing: border-box;
}

body {
  font-family: 'Lato', 'Noto Sans KR', 'Apple SD Gothic Neo', -apple-system, BlinkMacSystemFont, sans-serif;
  font-size: 9.2pt;
  line-height: 1.46;
  color: #1f2937;
  margin: 0;
  padding: 0;
  word-break: keep-all;
  overflow-wrap: break-word;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

a {
  color: #008698;
  text-decoration: none;
}

code {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 8.2pt;
  background: #f1f5f9;
  color: #0f172a;
  padding: 0.5px 3.5px;
  border-radius: 3px;
}

/* Header */
.cv-header {
  margin-bottom: 10px;
}

.cv-header h1 {
  font-size: 20pt;
  font-weight: 900;
  letter-spacing: -0.02em;
  color: #111827;
  margin: 0 0 6px 0;
}

.title-sep {
  color: #9ca3af;
  font-weight: 400;
  margin: 0 2px;
}

.header-role {
  font-size: 13.5pt;
  font-weight: 700;
  color: #374151;
}

.contact-row {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  font-size: 8.6pt;
  color: #374151;
  align-items: center;
}

.contact-item {
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.icon {
  width: 10.5px;
  height: 10.5px;
  color: #1f2937;
  flex-shrink: 0;
}

.tagline {
  margin: 6px 0 10px 0;
  padding-left: 9px;
  border-left: 2.5px solid #008698;
  color: #374151;
  font-size: 9pt;
}

/* Sections */
.cv-section {
  margin-top: 11px;
}

.cv-section h2 {
  font-size: 10.5pt;
  font-weight: 900;
  letter-spacing: 0.05em;
  color: #111827;
  margin: 0 0 7px 0;
  padding-bottom: 3px;
  border-bottom: 1.5px solid #111827;
  break-after: avoid;
}

/* Organization header */
.org-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-top: 9px;
  margin-bottom: 1px;
  break-after: avoid;
}

.org-name {
  font-size: 10.6pt;
  font-weight: 700;
  color: #111827;
}

.org-role {
  font-size: 9.6pt;
  font-weight: 700;
  color: #374151;
}

.role-meta {
  display: flex;
  gap: 14px;
  font-size: 8.4pt;
  color: #4b5563;
  margin-bottom: 4px;
  break-after: avoid;
}

.meta-item {
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

/* Project titles */
.proj-title {
  font-size: 9.4pt;
  font-weight: 700;
  color: #111827;
  margin: 6px 0 2px 0;
  break-after: avoid;
}

/* Sub-category inside Publications & Patents */
.sub-cat {
  font-size: 9.2pt;
  font-weight: 700;
  color: #111827;
  margin: 7px 0 3px 0;
  break-after: avoid;
}

/* Lists */
ul.main-list {
  margin: 2px 0 5px 0;
  padding-left: 15px;
}

ul.sub-list {
  margin: 2px 0 3px 0;
  padding-left: 16px;
  list-style-type: circle;
}

li {
  margin-bottom: 2.5px;
  break-inside: avoid;
}

.dated-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
}

.dated-right {
  white-space: nowrap;
  font-size: 8.4pt;
  color: #4b5563;
}

/* Korean CV natural 2-page flow with comfortable readability (no forced page break) */
html[lang="ko"] body {
  font-size: 8.85pt;
  line-height: 1.42;
}

html[lang="ko"] .cv-section {
  margin-top: 9.5px;
}

html[lang="ko"] .cv-section h2 {
  font-size: 10.2pt;
  margin-bottom: 5.5px;
}

html[lang="ko"] .sub-cat {
  margin: 5.5px 0 2.5px 0;
  font-size: 9pt;
}

html[lang="ko"] ul.main-list {
  margin: 2px 0 4px 0;
}

html[lang="ko"] li {
  margin-bottom: 2px;
}

/* English CV compact tuning so Publications & Patents fit cleanly in 2 pages */
html[lang="en"] body {
  font-size: 8.45pt;
  line-height: 1.35;
}

html[lang="en"] .cv-section {
  margin-top: 7.5px;
}

html[lang="en"] .cv-section h2 {
  font-size: 9.8pt;
  margin-bottom: 4.5px;
}

html[lang="en"] .sub-cat {
  margin: 4px 0 2px 0;
  font-size: 8.6pt;
}

html[lang="en"] ul.main-list {
  margin: 1.5px 0 3.5px 0;
}

html[lang="en"] .cv-section[data-section="projects-writing"] {
  break-before: page;
  margin-top: 0;
}

html[lang="en"] li {
  margin-bottom: 1.4px;
}
"""


def render_pdf(input_md: Path, output_pdf: Path):
    md_text = input_md.read_text(encoding="utf-8")
    body_html = parse_markdown(md_text)
    lang = "en" if input_md.stem.endswith("-en") else "ko"
    full_html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <title>Hyuntak Kim · AI Research Engineer CV</title>
  <style>{CSS}</style>
</head>
<body>
{body_html}
</body>
</html>
"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(full_html)
        tmp_path = Path(tmp.name)

    try:
        cmd = [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={output_pdf}",
            tmp_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"Rendered PDF: {output_pdf}")
    finally:
        tmp_path.unlink(missing_ok=True)


def main():
    if len(sys.argv) == 3:
        render_pdf(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
    elif len(sys.argv) == 2 and sys.argv[1] == "--en":
        render_pdf(ROOT / "profile-en.md", ROOT / "htkim_cv_en_261206.pdf")
    elif len(sys.argv) == 2 and sys.argv[1] == "--all":
        render_pdf(INPUT_MD, OUTPUT_PDF)
        render_pdf(ROOT / "profile-en.md", ROOT / "htkim_cv_en_261206.pdf")
    else:
        render_pdf(INPUT_MD, OUTPUT_PDF)


if __name__ == "__main__":
    main()
