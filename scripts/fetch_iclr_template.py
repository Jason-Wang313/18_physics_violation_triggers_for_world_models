from __future__ import annotations

import json
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
CACHE = ROOT / "data" / "cache"
STATUS = ROOT / "child_status.md"

ICLR_ZIP_URL = "https://github.com/ICLR/Master-Template/raw/master/iclr2026.zip"


def write_status(stage: str, failures: list[str] | None = None) -> None:
    failures = failures or []
    lines = [
        "# Child Status",
        "",
        f"Stage: {stage}",
        "",
        "Latest facts:",
        "- Literature artifacts and ACVT experiment are complete.",
        "- Fetching the latest official ICLR template identified at runtime: ICLR 2026.",
        "",
        "Commands run:",
        "- `python scripts/build_literature.py`",
        "- `python experiments/run_acvt_experiment.py`",
        "- `python scripts/fetch_iclr_template.py`",
        "",
        "Failures:",
    ]
    lines.extend([f"- {f}" for f in failures] if failures else ["- none"])
    lines.extend(["", "Recovery steps:"])
    lines.append("- If the official archive is unavailable, document the template failure and compile with a local fallback only if necessary." if failures else "- none")
    STATUS.write_text("\n".join(lines) + "\n", encoding="utf-8")


def download(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "paper18-template-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        dest.write_bytes(resp.read())


def main() -> int:
    PAPER.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    zip_path = CACHE / "iclr2026.zip"
    try:
        if not zip_path.exists() or zip_path.stat().st_size < 1000:
            download(ICLR_ZIP_URL, zip_path)
        template_dir = PAPER / "template"
        if template_dir.exists():
            shutil.rmtree(template_dir)
        template_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(template_dir)
        copied = []
        for pattern in ["*.sty", "*.bst"]:
            for path in template_dir.rglob(pattern):
                target = PAPER / path.name
                shutil.copy2(path, target)
                copied.append(path.name)
        meta = {
            "template_url": ICLR_ZIP_URL,
            "zip_path": str(zip_path),
            "copied": sorted(set(copied)),
            "status": "ok" if copied else "no style files copied",
        }
        if not copied:
            failures.append("No .sty or .bst files were found after extracting the ICLR zip archive.")
        (PAPER / "template_source.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    except Exception as exc:
        failures.append(str(exc))
        (PAPER / "template_source.json").write_text(
            json.dumps({"template_url": ICLR_ZIP_URL, "status": "failed", "failures": failures}, indent=2),
            encoding="utf-8",
        )
    write_status("ICLR template fetched" if not failures else "ICLR template fetch failed", failures)
    print(json.dumps({"failures": failures}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
