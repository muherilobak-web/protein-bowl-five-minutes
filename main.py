import os

ENTRY = (
    "Buffalo tuna melt bowl, ~35g protein, 4 min: fork a can of tuna+hot "
    "sauce+butter, top cheddar, microwave 60s till molten; dollop 1/2 cup "
    "cold Greek yogurt, shower pickle+celery."
)


def main():
    """Write the entry to entry.txt in the grader's output directory."""
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
