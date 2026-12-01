"""Rebuild the browser downloads from the canonical skill and report template."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

OUT = Path(__file__).resolve().parent
SKILL = OUT.parent / "skills" / "benchmark-resume"
instructions = (SKILL / "SKILL.md").read_text(encoding="utf-8")
template = (SKILL / "assets/report-template.html").read_text(encoding="utf-8")
body = instructions[instructions.index("## Role"):]
body = body.replace("[the report template](assets/report-template.html)", "the HTML template appended below")
intro = """HireReady website workflow

Use these instructions when the user requests a HireReady review. Use the resume attached
in the conversation. If browsing, file export or inspection is unavailable, state which
steps you could complete. If Word export is unavailable, offer the confirmed draft as
copyable text and identify the Word checks still outstanding.

"""
(OUT / "HireReady.txt").write_bytes((intro + body + "\n\n## HTML report template\n\n" + template).encode())
with ZipFile(OUT / "HireReady.zip", "w") as archive:
    for relative in ("SKILL.md", "assets/report-template.html"):
        item = ZipInfo(f"{SKILL.name}/{relative}")
        content = (SKILL / relative).read_text(encoding="utf-8").encode()
        archive.writestr(item, content, compress_type=ZIP_DEFLATED)
