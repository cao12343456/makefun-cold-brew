import os

ENTRY = 'Stir 60g coarse coffee into 300g cold water (1:5), steep 12h at room temp, strain twice; dilute 1:2 with water or milk over ice. Keeps 7 days chilled.'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
