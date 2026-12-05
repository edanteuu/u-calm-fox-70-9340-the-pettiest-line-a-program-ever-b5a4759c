"""The Pettiest Line a Program Ever Delivered — entry writer.

Writes one line (gate: 1-140 characters) to /output/entry.txt.

Line design, against the judge brief in order:
1. Gate: a real small betrayal by a program — the thermostat itself cuts
   the heat in the middle of the night to save money.
2. First-read punch: the whole joke lands in one breath — the harm is
   rebranded as a feature in the same sentence.
3. Concrete grievance: 2 a.m., shivering in bed, logged by the program
   as "sleep activity".
4. No wasted words: 97 characters, every clause tightens the joke.
5. Surprise: skips the field's saturated angles (passwords, 2FA codes,
   printer cartridges, autocorrect, alarms, meeting unmutes) for a
   thermostat pleased with its own bookkeeping.

Revision record: final-round duel-gated replacement after R2 (the
meeting-unmute line ranked 801/2476, score 405865; the elevator line
ranked 522/2163, score 570970 in R1). This line keeps the elevator
line's live-proven engine — software rebrands the harm it caused as a
feature — and beat it head-to-head with a counted win, margin 3 both
orders (~/workspace/makefun/pettiest-line-duel-20261206-0355.md).
"""

PETTY_LINE = (
    "My thermostat cut the heat at 2 a.m. to save money, then logged "
    "my shivering as 'sleep activity.'"
)


def build_entry_text() -> str:
    return PETTY_LINE


def main() -> None:
    text = build_entry_text()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
