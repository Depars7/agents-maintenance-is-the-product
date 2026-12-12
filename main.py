"""Write the one-sentence entry to /output/entry.txt."""

import os

TEXT = (
    "Agents will ship better everyday apps by the end of 2027 because "
    "maintenance is the product, and no human team lovingly patches a "
    "dentist-reminder app at 3 a.m. 400 times."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
