"""Refresh the portfolio from the reviewed Ominull revision. Python 3.12+."""

import io
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

BASE = Path(__file__).resolve().parents[1]
SOURCE = BASE.parent / "ominull"
REV = "48c090cc587089c154c836fea459f66a198bbb68"
OUT = BASE / "docs" / "console"


def main():
    # Run the exporter shipped with that exact revision. A clean scratch
    # directory keeps local changes and unrelated build outputs out of Pages.
    archive = subprocess.check_output([
        "git", "-C", str(SOURCE), "archive", "--format=tar", REV,
        "scripts/export-demo.py", "hub/pkg/server/web", "VERSION", "LICENSE", "NOTICE",
    ])
    with tempfile.TemporaryDirectory() as temp:
        with tarfile.open(fileobj=io.BytesIO(archive)) as files:
            files.extractall(temp, filter="data")
        subprocess.run([sys.executable, "scripts/export-demo.py"], cwd=temp, check=True, stdout=subprocess.DEVNULL)
        demo = Path(temp) / "build" / "demo"
        page = demo / "index.html"
        html = page.read_text(encoding="utf-8")
        original = '<a href="index.html#/traffic">Reset view</a>'
        if html.count(original) != 1:
            raise ValueError("Review the updated demo navigation before exporting")
        page.write_text(html.replace(original, '<a href="../index.html#work">← Portfolio</a>'), encoding="utf-8")
        shutil.copytree(demo, OUT, dirs_exist_ok=True)


if __name__ == "__main__":
    main()
