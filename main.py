import os

LINE = "The dots stopped, so I'm eating my noodles cold like a man reading his own breakup in Morse code."


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
