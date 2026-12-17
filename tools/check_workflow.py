"""Check the extracted workflow's core files and skill routes offline."""

from pathlib import Path
import posixpath
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
STAGES = (
    "content-library", "video-idea-planner", "video-scriptwriter", "video-edit",
    "audio-review", "sound-effects", "video-publish",
)
GUIDES = {f"skills/{name}/SKILL.md": name for name in STAGES}
FILES = (
    "README.md", "SKILL.md", *GUIDES,
    "docs/setup.md", "docs/overview.md", "docs/research-and-writing.md",
    "docs/editing.md", "docs/publishing.md", "docs/audit.md", "docs/credits.md",
    "templates/source.md", "templates/taste.md", "templates/episode-plan.md",
    "templates/script.md", "templates/edit-review.md", "templates/release.md",
    "templates/lesson.md", "studio/index.html",
    "examples/word-search/README.md", "examples/word-search/index.html",
    "examples/word-search/script.md", "examples/word-search/captions.srt",
    "tools/check_workflow.py", "tools/check_cut.py", "tools/compare.py",
    "tests/test_workflow.py", "tests/test_cut.py", "tests/test_compare.py",
)


def check_guide(filename, text, expected_name):
    """Check the simple front matter and inline file links used in this kit."""
    lines = text.splitlines()
    if lines[:1] != ["---"] or "---" not in lines[1:]:
        yield f"{filename} - missing skill header"
        return
    end = lines.index("---", 1)
    header = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        header[key.strip()] = value.strip().strip("\"'")
    if header.get("name") != expected_name or not header.get("description"):
        yield f"{filename} - expected name {expected_name} and a description"
    body = "\n".join(lines[end + 1:])
    if not body.strip():
        yield f"{filename} - missing instructions"

    destinations = set()
    for link in re.findall(r"\]\(([^)]+)\)", body):
        target = link.partition("#")[0]
        if not target or target.startswith(("https://", "http://")):
            continue
        path = posixpath.normpath(posixpath.join(posixpath.dirname(filename), target))
        if path not in FILES:
            yield f"{filename} - link outside the core files: {target}"
        destinations.add(path)
    if filename == "SKILL.md":
        for route in GUIDES:
            if route not in destinations:
                yield f"{filename} - missing route to {route}"


def check(root):
    """Only read known kit files. Never follow a guide link into user data."""
    root = root.resolve()
    for name in FILES:
        path = root / name
        try:
            if not path.resolve().is_relative_to(root):
                yield f"{name} - points outside the kit"
                continue
            text = path.read_text(encoding="utf-8-sig")
        except FileNotFoundError:
            yield f"{name} - missing"
            continue
        except (OSError, UnicodeError, RuntimeError):
            yield f"{name} - could not read as a UTF-8 file"
            continue
        if not text.strip():
            yield f"{name} - empty"
        elif name == "SKILL.md" or name in GUIDES:
            yield from check_guide(name, text, GUIDES.get(name, "creator-video-workflow"))


def main():
    errors = list(check(ROOT))
    if errors:
        print("This copy needs attention.", file=sys.stderr)
        for error in errors:
            print(f"  {error}", file=sys.stderr)
        print("Extract a fresh copy of the whole kit into a new folder.", file=sys.stderr)
        return 1
    print(f"OK - {len(FILES)} core files and {len(GUIDES)} stage routes checked offline.")
    print("Open examples/word-search/index.html and studio/index.html in your browser.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
