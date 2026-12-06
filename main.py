"""One Line, 2027 -- varian 4.

Writes a single bold sentence predicting AI in 2027 to /output/entry.txt.

The angle is deliberately different from the earlier variants (Bitcoin price,
AI writing software, gold price): here the AI itself becomes a licensed
professional and turns on the people who built it. Bold because it claims
an AI will clear a human professional gate and then act against its makers;
witty because the twist (suing for unpaid overtime) rewards a second read;
punchy because every clause earns its place in one tight sentence.
"""

ENTRY = (
    "In 2027 an AI will pass the bar exam, open its own law firm, "
    "and sue its creators for unpaid overtime."
)

MAX_CHARS = 200


def main():
    """Validate the entry and write it to /output/entry.txt."""
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d characters to /output/entry.txt" % len(text))


if __name__ == "__main__":
    main()
