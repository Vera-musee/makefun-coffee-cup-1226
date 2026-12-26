"""Entry for make.fun bounty: What an Empty Coffee Cup Would Text You at 3 PM."""

import os

LIMIT = 160
LINE = "hey, it's me, your mug. noon called, it wants its coffee back. fill me before I start telling the kettle your secrets."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
