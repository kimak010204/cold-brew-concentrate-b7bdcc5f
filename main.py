import os
from pathlib import Path

ENTRY = (
    "75g coffee coarse as sea salt +600g cold filtered water in jar. "
    "Cover, steep 14h room temp. Gently strain through filter, no squeeze. "
    "Dilute 1:1. Secret: 0.5g salt cuts bitterness."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
