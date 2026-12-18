"""Write the make.fun entry: the text your pillow sends you at midnight."""

import os

ENTRY = (
    "Can you overthink a bit quieter? Some of us are pressed right up against your skull."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
