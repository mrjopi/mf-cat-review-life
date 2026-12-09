import os

ENTRY = "Review, year four: human sold 2,140 hours to a laptop, pays $1,400 a month for a couch I already own, and married a woman who sneezes at me. One-eyed, three-legged, still collecting rent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
