"""Check the published Markdown files, leaving historical plans untouched."""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
RULE = re.compile(r'^<a name="(dsp-[a-z]+-\d{3})"></a>\s+### (.+)$', re.MULTILINE)
ANCHOR = re.compile(r'<a name="([^"]+)"></a>')
LINK = re.compile(r"\]\(([^)]+)\)")
MATH = re.compile(r"\$\$(.+?)\$\$|\$([^$\n]+)\$", re.DOTALL)
# Use \thinspace, \lt and \gt to preserve spacing and comparisons on GitHub.
# GitHub can collapse equations containing \tag into a narrow column.
UNSAFE = re.compile(r"\^\*|\\[{},]|\\(?:operatorname|tag)\b|[<>]")


def markdown(text: str) -> str:
    """Exclude fenced blocks and inline code from checks."""
    text = re.sub(r"^(~~~|```).*?^\1[ \t]*$", "", text, flags=re.MULTILINE | re.DOTALL)
    return re.sub(r"`[^`\n]*`", "", text)


def anchors(text: str) -> set[str]:
    """Collect explicit rule anchors and the simple heading slugs used here."""
    headings = re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE)
    return set(ANCHOR.findall(text)) | {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}


def check_rules(text: str) -> list[str]:
    """Compare the hand-maintained index with the anchored headings in reading order."""
    errors = []
    rules = RULE.findall(text)
    ids = [anchor for anchor, _ in rules]
    titles = [title for _, title in rules]
    if not rules or ids != ANCHOR.findall(text) or titles != re.findall(r"^### (.*)$", text, re.MULTILINE):
        errors.append("Each convention needs one permanent anchor directly above its ### heading")
    if len(ids) != len(set(ids)):
        errors.append("Duplicate convention IDs")
    errors.extend(
        f"Remove the ID from the heading {title!r}"
        for title in titles
        if re.search(r"\bDSP-[A-Z]+-\d{3}\b", title, re.IGNORECASE)
    )

    if "[Convention Index](#convention-index)" not in text.partition("\n## ")[0]:
        errors.append("Missing Convention Index link in the top navigation")
    _, _, index = text.partition("\n## Convention Index\n")
    lines = index.strip().splitlines()
    if (
        len(lines) < 2
        or lines[0].replace(" ", "") != "|ID|Convention|"
        or not re.fullmatch(r"(\| *:?-+:? *){2}\|", lines[1])
    ):
        return [*errors, "Missing or malformed Convention Index table"]

    rows = lines[2:]
    if len(rows) != len(rules):
        errors.append(f"Convention Index has {len(rows)} rows for {len(rules)} entries")
    for n, ((anchor, title), row) in enumerate(zip(rules, rows, strict=False), start=1):
        link = f"[{anchor.upper()}](#{anchor})"
        if [cell.strip() for cell in row.split("|")] != ["", link, title, ""]:
            errors.append(f"Convention Index row {n} should be | {link} | {title} |")
    return errors


def check_diagram(path: Path) -> list[str]:
    """Catch exports that discard the editable model or freeze one theme."""
    try:
        svg = ET.parse(path).getroot()
        model = ET.fromstring(svg.get("content", ""))
    except ET.ParseError:
        return [f"{path.name} has missing or invalid draw.io data"]
    if model.tag not in {"mxfile", "mxGraphModel"}:
        return [f"{path.name} has no draw.io model"]
    if not any("light-dark(" in node.get("style", "") for node in svg.iter()):
        return [f"{path.name} has no adaptive colors"]
    return []


def main() -> int:
    """Validate the active reference and report all broken links together."""
    reference = ROOT / "dsplingo.md"
    raw = reference.read_text(encoding="utf-8")
    words = len(raw.split())
    docs = {path: markdown(path.read_text(encoding="utf-8")) for path in ROOT.glob("*.md")}
    errors = check_rules(docs[reference])
    if words > 3000:
        errors.append(f"{reference.name} exceeds 3,000 words ({words})")

    for path, text in docs.items():
        for display, inline in MATH.findall(text):
            if unsafe := UNSAFE.search(display or inline):
                errors.append(f"{path.name} uses unsafe math syntax {unsafe[0]!r}")
        for link in LINK.findall(text):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.is_file():
                errors.append(f"{path.name} links to missing file {url.path}")
            elif target.name.endswith(".drawio.svg"):
                errors.extend(check_diagram(target))
            elif url.fragment and target in docs and unquote(url.fragment) not in anchors(docs[target]):
                errors.append(f"{path.name} links to missing anchor {link}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Reference checks passed ({len(RULE.findall(raw))} rules, {words} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
