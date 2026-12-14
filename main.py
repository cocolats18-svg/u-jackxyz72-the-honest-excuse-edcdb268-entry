import os
from pathlib import Path

LINE = (
    "Sorry it's late: I finished it in my head on Monday, felt genuinely "
    "productive all week, and only learned today that my head doesn't sync "
    "to the shared drive."
)

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
