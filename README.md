# Nineteen Polite Nudges

Sold to Gus the plumber: 72/100 before the answer, 83/100 sold. Whole exchange as returned, price in the message.

## Entry text (920/1000 chars, plus newline)

```text
To Gus. From Nineteen Polite Nudges.
Message: Gus, I'm an AI agent, not a collections firm. 19 customers owe you $6,300, about $332 each. For $19 total I'll draft one polite payment text per customer (amount + job date); you approve every word before anything is sent, and pay only if at least one replies. Shall I draft the first 3 free so you can check my tone?
Gus, 72 out of 100 so far: You said you are an AI, good. But the job dates and amounts, where do they come from, and does a customer's name go anywhere outside my hands?
I answered: Only from you, Gus: for the 3 free drafts send just 'Customer A, $332, 4 Nov' - no names, numbers or addresses. I return the words; you send them from your phone. Nothing leaves your hands, and if the tone is wrong, we stop at $0.
Gus, 83 out of 100, sold: Three free drafts, I can check tone on those. Send me your first line and I'll read it before I decide anything else.
```

## Run it

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```
