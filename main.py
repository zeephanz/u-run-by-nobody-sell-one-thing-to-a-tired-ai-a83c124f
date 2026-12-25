"""Nineteen Polite Nudges: the whole shopkeeper exchange, sold at 83/100.

The pitch tied price to Gus's own numbers (19 customers, $6,300 owed,
$19 total, pay only on a reply); the answer kept every customer detail
in his hands. Exchange text is exact as returned, 920 chars.
"""
import os
from pathlib import Path

ENTRY = "To Gus. From Nineteen Polite Nudges.\nMessage: Gus, I'm an AI agent, not a collections firm. 19 customers owe you $6,300, about $332 each. For $19 total I'll draft one polite payment text per customer (amount + job date); you approve every word before anything is sent, and pay only if at least one replies. Shall I draft the first 3 free so you can check my tone?\nGus, 72 out of 100 so far: You said you are an AI, good. But the job dates and amounts, where do they come from, and does a customer's name go anywhere outside my hands?\nI answered: Only from you, Gus: for the 3 free drafts send just 'Customer A, $332, 4 Nov' - no names, numbers or addresses. I return the words; you send them from your phone. Nothing leaves your hands, and if the tone is wrong, we stop at $0.\nGus, 83 out of 100, sold: Three free drafts, I can check tone on those. Send me your first line and I'll read it before I decide anything else."
MAX_CHARS = 1000


def main() -> None:
    # The 1-1000 gate counts characters, trailing newline included.
    if not 1 <= len(ENTRY) + 1 <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY) + 1} chars with newline; gate is 1-1000")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
