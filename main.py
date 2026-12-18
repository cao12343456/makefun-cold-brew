"""Write the cold brew entry to /output/entry.txt."""

import os

ENTRY = "Stir 60g coarse coffee into 300g cold water (1:5), steep 12h at room temp, strain twice; dilute 1:2 with water or milk over ice. Keeps 7 days chilled."


def output_dir():
    """Prefer the grader's /output, fall back to a local output/ folder."""
    # Try the absolute grader path first, then a relative fallback.
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
