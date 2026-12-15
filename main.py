import os
from pathlib import Path

ENTRY = "5:00. I forwarded Mochi your 2:13 a.m. text 'tell no one I ate the lasagna'; she's judging from your pillow, snooze filed for divorce."


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")
    if not ENTRY.endswith("."):
        raise ValueError("entry must end with a period")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
