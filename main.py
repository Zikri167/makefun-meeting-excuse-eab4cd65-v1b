import os

SENTENCE = "Sorry, I rehearsed my apology for missing the meeting so long that I missed the meeting."


def main():
    text = SENTENCE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(text)
    print(SENTENCE)


if __name__ == "__main__":
    main()
