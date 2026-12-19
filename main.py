"""A pillow files its own defence statement.

The joke flips a courtroom alibi onto bedroom furniture: the pillow
admits holding the sleeper's head, then pleads down from mastermind
to mere accomplice because the human asked for five more minutes.
"""

import os

TESTIMONY = (
    "I only held his head because he whispered 'five more minutes' "
    "and legally that makes me an accomplice, not the mastermind."
)


def check_testimony(line):
    if len(line) > 160:
        raise ValueError(f"testimony runs {len(line)} chars, limit is 160")
    if "\n" in line or "\r" in line:
        raise ValueError("an alibi must fit on one line")
    return line


def deliver(line):
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    deliver(check_testimony(TESTIMONY))
