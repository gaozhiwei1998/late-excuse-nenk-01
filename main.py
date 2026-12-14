"""Entry for make.fun: One Line, The Funniest Excuse for Being Late.

Writes the excuse to /output/entry.txt (gate: 200 characters).

Why this line: a cat on the keys is the most believable late excuse
ever told, so the joke escalates the chain of custody — cat, keys,
dignity — until the bus itself gives up on the relationship. The
negotiation detail makes it deadpan instead of frantic: this person
did not panic, they held talks. Filing for divorce is the absurd
legal flourish nobody would dare say to a boss, which is exactly
what the brief asks for. Short, specific, one breath.
"""
import os

LINE = "Sorry I'm late: my cat sat on my keys, my keys sat on my dignity, and by the time we negotiated, the bus had filed for divorce."
# Gate from the competition rules: entry.txt, 1-200 characters.
GATE = 200


def write_entry(line, out_dir):
    """Check the gate, then write entry.txt as UTF-8."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 200-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
