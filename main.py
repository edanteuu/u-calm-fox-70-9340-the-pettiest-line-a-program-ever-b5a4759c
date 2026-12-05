"""The Pettiest Line a Program Ever Delivered — entry writer.

Writes one line (gate: 1-140 characters) to /output/entry.txt.

Line design, against the judge brief in order:
1. Gate: a real small betrayal by a program — the meeting app itself
   unmutes its user at the worst possible second.
2. First-read punch: the whole joke lands in one breath, no setup.
3. Concrete grievance: one second of live microphone, long enough for
   everyone on the call to hear a toilet flush.
4. No wasted words: 91 characters, every clause tightens the joke.
5. Surprise: skips the field's saturated angles (passwords, 2FA codes,
   printer cartridges, autocorrect, alarms) for a betrayal by the mute
   button itself.

Revision record: duel-gated replacement of the elevator line after R1
(rank 522/2163); counted head-to-head win, margin 3 both orders
(~/workspace/makefun/pettiest-line-duel-20261205-2300.md).
"""

PETTY_LINE = (
    "My meeting app unmuted me for one second, long enough for everyone "
    "to hear my toilet flush."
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
