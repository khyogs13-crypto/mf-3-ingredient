"""Write the one-line recipe entry to /output/entry.txt."""

import os

LINE = (
    "Roast sweet-potato halves cut-side down at 220°C till caramel-dark, "
    "whip hot flesh with miso and browned butter — sweet-salty silk, tasting-menu style."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
