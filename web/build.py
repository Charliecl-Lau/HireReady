"""Rebuild the browser downloads from the canonical skill and report template."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

OUT = Path(__file__).resolve().parent
SKILL = OUT.parent / "skills" / "benchmark-resume"
benchmark = (SKILL / "benchmark.md").read_text(encoding="utf-8")
interview = (SKILL / "interview.md").read_text(encoding="utf-8")
revision = (SKILL / "revision.md").read_text(encoding="utf-8")
template = (SKILL / "assets/report-template.html").read_text(encoding="utf-8")
benchmark = benchmark.replace("[the report template](assets/report-template.html)", "the HTML template appended below")
(OUT / "HireReady.txt").write_bytes((benchmark + "\n## HTML report template\n\n" + template).encode())
(OUT / "HireReady-interview.txt").write_bytes(interview.encode())
(OUT / "HireReady-revision.txt").write_bytes(revision.encode())
(OUT / "HireReady-dot.txt").write_bytes((SKILL / "dot.md").read_text(encoding="utf-8").encode())
with ZipFile(OUT / "HireReady.zip", "w") as archive:
    for relative in ("SKILL.md", "benchmark.md", "interview.md", "revision.md", "dot.md", "assets/report-template.html"):
        item = ZipInfo(f"{SKILL.name}/{relative}")
        content = (SKILL / relative).read_text(encoding="utf-8").encode()
        archive.writestr(item, content, compress_type=ZIP_DEFLATED)
