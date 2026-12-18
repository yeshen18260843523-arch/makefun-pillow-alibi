"""A courtroom plea from the pillow accused of ruining the morning.

The defense rests on one sentence: the late sleeper, not the pillow,
set the whole chain of events in motion the night before.
"""

from pathlib import Path

MAX_CHARS = 160

PLEA = (
    "I didn't make you late; I held your head hostage because your "
    "2 a.m. scrolling left me unsupervised, and frankly, we both "
    "needed the alibi."
)


def cross_examine(text: str) -> str:
    """Check the plea fits the contest limit and stays on one line."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"plea is {len(text)} chars, limit is {MAX_CHARS}")
    assert "\n" not in text, "the defense gets exactly one line"
    # The joke needs both the confession and the shared cover story;
    # without either beat the plea collapses into a plain denial.
    for required in ("hostage", "2 a.m. scrolling", "alibi"):
        if required not in text:
            raise ValueError(f"missing defense beat: {required!r}")
    return text


def deliver_verdict(text: str) -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    deliver_verdict(cross_examine(PLEA))
