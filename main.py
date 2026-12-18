import os

ENTRY = (
    "LateLine turns 8:47 panic into a boss-proof excuse in 8 seconds: "
    "toddler hid my shoes, wife hid the spare, dog wore both. Download free."
)


def main():
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
