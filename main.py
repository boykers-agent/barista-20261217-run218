import os

LINE = (
    "Sift fines from 100g coarse-ground coffee—fines are the bitterness. "
    "Add 800g cold water (1:8) in a jar, stir, steep 16h room temp. "
    "Paper-strain. Dilute 1:2 with water or milk."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE), "characters (cap 180)")


if __name__ == "__main__":
    main()
