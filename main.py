import json
import re
from pathlib import Path
from docxtpl import DocxTemplate, RichText

TEMPLATE = Path(__file__).parent / "template.docx"
DATA = Path(__file__).parent / "data.json"
OUTPUT = Path(__file__).parent / "output.docx"

# Matches **bold**, [text](url), \n, or plain text segments
_MD_PATTERN = re.compile(r'\*\*(.+?)\*\*|\[([^\]]+)\]\(([^)]+)\)|\n|([^\*\[\n]+)')


def parse_md(text: str, doc: DocxTemplate) -> RichText:
    # Convert "- item" / "* item" list markers to unicode bullets
    text = re.sub(r'(^|\n)[*-] ', r'\1• ', text)
    rt = RichText()
    for m in _MD_PATTERN.finditer(text):
        bold_text, link_label, link_url, plain = m.groups()
        if bold_text is not None:
            rt.add(bold_text, bold=True)
        elif link_label is not None:
            rt.add(link_label, url_id=doc.build_url_id(link_url))
        elif plain is not None:
            rt.add(plain)
        else:
            rt.add("\n")
    return rt


def main():
    if not DATA.exists():
        raise FileNotFoundError(f"Data file not found: {DATA}")

    data = json.loads(DATA.read_text(encoding="utf-8"))
    doc = DocxTemplate(TEMPLATE)

    erfahrungen = [
        {
            "zeitraum": exp["zeitraum"],
            "schwerpunkt": exp["schwerpunkt"],
            "firma": exp["firma"],
            "taetigkeiten": parse_md(exp["taetigkeiten"], doc),
            "tools": parse_md(exp["tools"], doc),
        }
        for exp in data.get("erfahrungen", [])
    ]

    context = {
        "placeholder": data.get("placeholder", ""),
        "erfahrungen": erfahrungen,
    }

    doc.render(context)
    doc.save(OUTPUT)
    print(f"Done! Output written to {OUTPUT}")


if __name__ == "__main__":
    main()
