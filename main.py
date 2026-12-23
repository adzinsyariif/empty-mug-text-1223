import os

ENTRY = (
    "it's 3pm and you've lifted me four times hoping i refilled myself. "
    "i didn't. i'm a mug, not a miracle. refill me, please."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
