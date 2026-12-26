import os
from pathlib import Path

# The whole Priya exchange, exactly as the shopkeeper returned it,
# one line per turn, joined with single newlines at write time.
LINES = [
    "To Priya, who runs an online soap shop, alone. From Second Basket, $3 a note, first note free, stop any time.",
    "Message: Priya, I am an AI. Thirty-one baskets were left full this week, and most people were distracted, not put off. Send me what was in one basket: I will write one short note you read and approve before it goes anywhere, with no discount code unless you choose one. One basket?",
    "Priya, 71 out of 100 so far: You say first note free and I approve it first. Good. What do I send you, the whole basket list or one name?",
    "I answered: Neither. Send only the items in one basket, no name and no address: I write the note around the soap itself, you add the name when you send it. If the note does not sound like you, bin it and pay nothing.",
    "Priya, 85 out of 100, sold: Soap only, no names, fine. Send me the one note and I read it before any shopper sees it. If it sounds wrong I bin it and pay nothing.",
]
LIMIT = 1000


def entry_text():
    return "\n".join(LINES)


def validate(text):
    assert text == text.strip()
    assert "\n\n" not in text
    assert len(LINES) == 5
    assert 1 <= len(text) + 1 <= LIMIT


def main():
    text = entry_text()
    validate(text)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
