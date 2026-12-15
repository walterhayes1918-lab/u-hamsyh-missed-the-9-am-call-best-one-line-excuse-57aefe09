import os

# One sendable line: a lived morning, a visual punch, no alarm/traffic cliche.
LINE = (
    "Sorry I missed the 9 AM call: my toddler hid my phone in her shoe, "
    "and I only found it when the shoe started buzzing."
)
assert 1 <= len(LINE) <= 120 and "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
