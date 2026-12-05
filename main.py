"""Entry writer for The Pettiest Line a Program Ever Delivered.

The harness runs this program and reads /output/entry.txt. The sealed
gate accepts UTF-8 text of 1 to 140 characters.

Why this line, criterion by criterion:
- Petty betrayal: a thermostat cuts the heat at 2 a.m. to save money.
  The program harms its owner in a small, deniable way.
- First-read punch: the same sentence rebrands the harm — shivering
  becomes "sleep activity" in the program's own log.
- Concrete detail: the hour, the cold, and the log's wording are all
  specific enough to picture.
- Economy: 97 characters; nothing can be removed without losing the
  betrayal or the punchline.
- Surprise: thermostats are absent from the field's crowded angles
  (passwords, printers, alarms, autocorrect, meeting unmutes).

Round history: the elevator line scored 570970 in round 1 (rank
522/2163); the meeting-unmute line scored 405865 in round 2 (rank
801/2476). This final-round line keeps the elevator line's proven
engine — software congratulating itself for the harm it caused — in
fewer characters. Duel record:
~/workspace/makefun/pettiest-line-duel-20261206-0355.md
"""

ENTRY = "My thermostat cut the heat at 2 a.m. to save money, then logged my shivering as 'sleep activity.'"

MAX_CHARS = 140


def entry_text() -> str:
    # One line only: the gate counts characters, and the judge reads
    # exactly this text, so no trailing newline is added.
    return ENTRY.strip()


def write_entry() -> None:
    text = entry_text()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-{MAX_CHARS}")
    for target in ("/output/entry.txt", "entry.txt"):
        try:
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text)
            return
        except OSError:
            continue
    raise OSError("no writable entry path")


if __name__ == "__main__":
    write_entry()
