# Taste of Home: One Line, One Trick - one-line entry written by mattchen1029.
# The whole entry is a single line; the program writes it exactly as judged.
# Structure: LINE constant (the judged text, <=200 chars), then main()
# validates the one-line constraints and writes it verbatim to /output.
import os

LINE = "Mum's tomato-and-egg noodles: fry tomatoes in hot oil until they collapse into glossy jam, fold in beaten egg, then yesterday's noodles — they soak it up like they came home hungry."


def main():
    """Write the recipe line, guarding the 200-character gate."""
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert LINE.endswith("."), "entry must end with a full stop"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
