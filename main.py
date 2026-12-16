import os

# More specific than a generic low-balance joke: the purchase demotes
# the balance itself, which gives the account a wounded, personal voice.
LINE = (
    "Hi, it's your balance. That $89.99 'limited edition' thing at 2 A.M. "
    "just demoted me from emergency fund to emotional support number. "
    "Please dream-shop instead."
)


def main():
    assert 1 <= len(LINE) <= 179
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
