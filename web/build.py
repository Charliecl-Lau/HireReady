"""Rebuild the browser downloads from the canonical skill files."""

import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

OUT = Path(__file__).resolve().parent
SKILL = OUT.parent / "skills" / "benchmark-resume"
RAW = "https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main"
TEXT = {".md", ".py", ".html", ".svg", ".yaml", ""}

# Each prompt works on its own, so it carries the shared rules and everything its feature needs.
PROMPTS = {
    "HireReady.txt": ("Resume Benchmark", ["common.md", "benchmark.md", "assets/report-template.html"]),
    "HireReady-rewrite.txt": ("Resume Rewrite", ["common.md", "interview.md", "revision.md"]),
    "HireReady-auto-apply.txt": ("Auto Apply", ["common.md", "auto-apply.md", "interview.md", "revision.md"]),
}
# Earlier setups link to these names, so each one points to the current file.
ALIASES = {
    "HireReady-interview.txt": "HireReady-rewrite.txt",
    "HireReady-revision.txt": "HireReady-rewrite.txt",
    "HireReady-dot.txt": "HireReady-auto-apply.txt",
}
WEB_LINKS = {"benchmark.md": "HireReady.txt", "interview.md": "HireReady-rewrite.txt",
             "revision.md": "HireReady-rewrite.txt", "auto-apply.md": "HireReady-auto-apply.txt"}


def content(relative):
    """Return file bytes, with LF line endings for text so builds match on every platform."""
    data = (SKILL / relative).read_bytes()
    return data.replace(b"\r\n", b"\n") if Path(relative).suffix in TEXT else data


def prompt(feature, files):
    def link(match):
        label, path = match[1], match[2]
        if path in files:
            return f"{label} (included below as {path})"
        if path in WEB_LINKS:
            return f"[{label}]({RAW}/web/{WEB_LINKS[path]})"
        return f"[{label}]({RAW}/skills/benchmark-resume/{path})"

    version = re.search(r'version: "(.+?)"', content("SKILL.md").decode())[1]
    parts = [f"HireReady {version}: {feature}\n\nFollow the workflow below for the {feature} feature. "
             "Files it refers to are included further down.\n"]
    for relative in files:
        text = content(relative).decode()
        if relative.endswith(".md"):
            text = re.sub(r"\[([^\]]+)\]\((?!https?:)([^)]+)\)", link, text)
        parts.append(f"===== {relative} =====\n\n{text}")
    return "\n".join(parts).encode()


def build(out=OUT):
    built = {name: prompt(*spec) for name, spec in PROMPTS.items()}
    built.update({alias: (f"This file has moved. Read {RAW}/web/{name} and follow it instead. "
                          "If you cannot open that link, ask the user to download the file from it and attach it.\n").encode()
                  for alias, name in ALIASES.items()})
    for name, data in built.items():
        (out / name).write_bytes(data)
    with ZipFile(out / "HireReady.zip", "w") as archive:
        for path in sorted(p for p in SKILL.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
            relative = path.relative_to(SKILL).as_posix()
            archive.writestr(ZipInfo(f"{SKILL.name}/{relative}"), content(relative), compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    (SKILL / "LICENSE").write_bytes((OUT.parent / "LICENSE").read_bytes())
    build()
