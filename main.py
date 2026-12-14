"""The Blanket Vote — entry for The Funniest Excuse You Overslept With."""

import os

TEXT = (
    "I woke up on time, saw rain, and my blanket called an emergency "
    "vote. Staying in bed won unanimously."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
