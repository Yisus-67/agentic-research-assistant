from __future__ import annotations

from pathlib import Path


def save_report(content: str, filepath: str = "final_report.txt") -> str:
    path = Path(filepath)
    path.write_text(content, encoding="utf-8")
    return str(path.resolve())
