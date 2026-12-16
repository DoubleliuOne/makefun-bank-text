import os

LINE = (
    "It's your bank account. You just bought something at 2 A.M. again. "
    "I am not angry, I am just very low."
)


def main():
    assert 1 <= len(LINE) <= 179
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
