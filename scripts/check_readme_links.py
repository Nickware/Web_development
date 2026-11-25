import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
IGNORED_DIRECTORIES = {".git", ".gradle", ".idea", "build", "dist", "node_modules", "platforms", "plugins"}
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
HEADING_PATTERN = re.compile(r"^\s{0,3}#{1,6} ?(.*?)\s*#*\s*$", re.MULTILINE)


def heading_slugs(markdown):
    seen = {}
    slugs = set()
    for heading in HEADING_PATTERN.findall(markdown):
        heading = re.sub(r"`([^`]*)`", r"\1", heading).lower()
        slug = re.sub(r"[^\w -]", "", heading, flags=re.UNICODE)
        slug = re.sub(r"\s+", "-", slug)
        occurrence = seen.get(slug, 0)
        seen[slug] = occurrence + 1
        slugs.add(slug if occurrence == 0 else f"{slug}-{occurrence}")
    return slugs


def markdown_destination(value):
    value = value.strip()
    if value.startswith("<") and ">" in value:
        return value[1 : value.index(">")]
    return value.split()[0]


def main():
    if not README.is_file():
        print(f"README not found: {README.relative_to(ROOT)}", file=sys.stderr)
        return 1

    broken = []
    checked = 0
    readmes = []

    for current, directories, filenames in os.walk(ROOT):
        directories[:] = [directory for directory in directories if directory not in IGNORED_DIRECTORIES]
        for filename in filenames:
            if filename.lower() != "readme.md":
                continue
            readme = Path(current) / filename
            if filename != "README.md":
                broken.append((str(readme.relative_to(ROOT)), "filename must be README.md"))
            else:
                readmes.append(readme)

    if README not in readmes:
        broken.append(("README.md", "root README was not discovered"))

    for readme in readmes:
        content = readme.read_text(encoding="utf-8")
        for match in LINK_PATTERN.finditer(content):
            destination = markdown_destination(match.group(1))
            parsed = urlsplit(destination)
            if parsed.scheme or parsed.netloc:
                continue

            checked += 1
            target = (readme.parent / unquote(parsed.path)).resolve() if parsed.path else readme
            try:
                target.relative_to(ROOT)
            except ValueError:
                broken.append((f"{readme.relative_to(ROOT)}: {destination}", "link escapes the repository"))
                continue

            if not target.exists():
                broken.append((f"{readme.relative_to(ROOT)}: {destination}", "target does not exist"))
                continue

            if parsed.fragment and target.is_file() and target.suffix.lower() in {".md", ".markdown"}:
                headings = heading_slugs(target.read_text(encoding="utf-8"))
                if unquote(parsed.fragment).lower() not in headings:
                    broken.append((f"{readme.relative_to(ROOT)}: {destination}", "heading does not exist"))

    if broken:
        for target, reason in broken:
            print(f"Invalid README entry {target!r}: {reason}", file=sys.stderr)
        return 1

    print(f"Validated {checked} local links across {len(readmes)} README.md files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
