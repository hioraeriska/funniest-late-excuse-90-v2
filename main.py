# schedule: blind slot until 2026-12-12T04:31:41Z, deadline 2026-12-13T00:30Z
import os
from pathlib import Path

LINE = "My bus driver, Dennis, stopped for a pigeon at 8:03 — the pigeon boarded, paid nothing, and still got there before me."


def validate_line(text):
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("entry must be one clean line")
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry line outside the 1-200 single-line gate")
    return text


def main():
    validate_line(LINE)
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    out = Path(raw) if raw and Path(raw).is_absolute() else Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
