# Taste of Home: One Line, One Trick - one-line entry written by mattchen1029.
# The whole entry is a single line; the program writes it exactly as judged.
import os

LINE = "Mum's tomato-and-egg noodles: fry tomatoes in hot oil until they collapse into glossy jam, fold in beaten egg, then yesterday's noodles — they soak it up like they came home hungry."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
