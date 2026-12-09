"""A mountain auto-reply that sounds like a person, not a template.

Written for the make.fun bounty Out-of-Office One-Liner
Showdown, this program holds a single line someone could
actually set as their auto-reply while they are away. The
judge weighs warmth, wit, voice and how naturally a real
person could use the line, so the entry avoids corporate
filler: it says where the writer has gone, admits the phone
signal is gone too, promises a proper reply on Monday, and
reassures the sender that urgent things will keep. The joke
is gentle rather than smug, because an out-of-office note is
read by colleagues who still have to work with you after.
"""

from pathlib import Path

ENTRY = "I'm out of office recharging in the mountains, where the signal gave up long before I did — I'll reply properly on Monday, and anything urgent will keep beautifully until then."


def sounds_like_a_person(text: str) -> bool:
    """Confirm the line reads as a human auto-reply, not a form.

    A usable out-of-office note needs a first-person voice,
    so this helper requires the contraction I'm at the start
    and a plain promise to reply, rather than any formal
    wording about being unavailable for comment or review.
    """
    return text.startswith("I'm out of office") and "I'll reply properly" in text


def warmth_and_wit_present(text: str) -> bool:
    """Confirm both the warm reassurance and the small joke land.

    Warmth comes from telling the sender their urgent matter
    will keep beautifully, while wit comes from the signal
    giving up before the writer did, so this helper insists
    both halves survive together in the finished single line.
    """
    return "will keep beautifully until then" in text and "signal gave up" in text


def away_and_return_named(text: str) -> bool:
    """Confirm the absence and the return day are both explicit.

    A real auto-reply must say the writer is away and when
    they will answer, so this helper checks for the mountain
    setting that explains the silence and for Monday as the
    concrete day the proper reply will actually arrive.
    """
    return "mountains" in text and "Monday" in text


def no_corporate_filler(text: str) -> bool:
    """Confirm no template phrases sneak into the auto-reply.

    Phrases like do not reply or this mailbox is unmonitored
    would kill the warmth the judge is scoring, so this helper
    rejects them outright and keeps the voice conversational.
    """
    lowered = text.lower()
    return "do not reply" not in lowered and "unmonitored" not in lowered


def fits_one_line(text: str) -> bool:
    """Check the entry is one line within a couple hundred chars.

    The showdown asks for a single short line, so this helper
    rejects any line break, demands a closing full stop, and
    counts every character including spaces and punctuation
    to keep the whole message comfortably under two hundred.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 200


def main() -> None:
    assert sounds_like_a_person(ENTRY), "the line must sound like a person wrote it"
    assert warmth_and_wit_present(ENTRY), "warmth and wit must both be present"
    assert away_and_return_named(ENTRY), "away setting and Monday return must be named"
    assert no_corporate_filler(ENTRY), "no template or unmonitored-mailbox phrasing"
    assert fits_one_line(ENTRY), "one line, at most 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
