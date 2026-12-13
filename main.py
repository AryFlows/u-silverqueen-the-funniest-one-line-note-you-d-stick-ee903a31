import os
from pathlib import Path

NOTE = "Morning, sleepyhead — I saved you the hot water, the good towel, and the last coffee. Try not to fall for me again. — me"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
