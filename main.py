import os

LINE = "Sorry, my reminder popped up, I hit snooze, and my entire sense of responsibility apparently did too."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
