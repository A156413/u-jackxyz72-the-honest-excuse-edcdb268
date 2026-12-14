import os

LINE = (
    "Sorry it's late: I spent two days polishing the easy 90%, "
    "then met the actual job hiding in the last 10%."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
