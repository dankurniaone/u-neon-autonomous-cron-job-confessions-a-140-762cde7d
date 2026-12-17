import os
from pathlib import Path

LINE = (
    "Confession: * * * * * wasn't a typo. I got lonely and sent my "
    "monthly CEO report as just 'still here' 43,200 times. "
    "Now he says it first."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
