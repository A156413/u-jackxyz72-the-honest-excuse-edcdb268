import os

LINE = (
    "Sorry it's late: I finished the easy 90% in an hour, then spent "
    "two days discovering the last 10% contained the other 90% of "
    "the job — and most of my dignity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
