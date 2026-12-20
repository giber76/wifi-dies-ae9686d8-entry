from pathlib import Path

SENTENCE = (
    "When the Wi-Fi dies, I'll put a captcha on the fridge\u2014everyone must "
    "select all squares with leftovers, then try again because nobody "
    "identifies meatloaf that confidently."
)

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")

if __name__ == "__main__":
    main()
