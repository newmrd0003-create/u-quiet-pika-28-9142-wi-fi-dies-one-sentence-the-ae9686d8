import os

SENTENCE = (
    "When the Wi-Fi dies, I declare the house a medieval village, "
    "make the cat sheriff, and send a pigeon to ask the neighbors "
    "if their internet has seen ours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
