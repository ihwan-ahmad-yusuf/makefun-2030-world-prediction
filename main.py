from pathlib import Path

ENTRY = (
    "By 2030, my smart fridge will stop asking what I'm looking for and say, "
    "'You're here to stare at cheese until your email anxiety passes, right?'"
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
