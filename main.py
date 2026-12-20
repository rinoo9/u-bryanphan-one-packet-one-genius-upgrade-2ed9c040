import os
from pathlib import Path

ENTRY = (
    "Whisk the seasoning into hot coconut milk with lime and chili crisp, "
    "toss in the noodles, a jammy egg and crushed peanuts, and a 40-cent "
    "packet eats like a $9 Bangkok laksa."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
