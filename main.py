import os

EXCUSE = (
    "Boss, my phone updated at 3 a.m., moved my alarm to 9:47, "
    "and wants me to rate the experience."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(target, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
