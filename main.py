"""An excuse that points the finger at an earlier version of me.

Rewritten for the make.fun bounty Best Excuse Wins, this
entry excuses a missed deadline without inventing traffic,
weather, or a villainous colleague. Its culprit is harder
to argue with because he no longer exists: the optimistic
earlier self who received the calendar reminder, nodded at
it, and went on believing the original estimate anyway.
That split is why the line works in a real standup. The
speaker is plainly guilty, yet the person who actually
made the bad decision has already left the room, and
every listener recognises having been both of them.
"""

from pathlib import Path

ENTRY = "Sorry I missed the deadline — my calendar sent the reminder to the version of me who still believed estimates."


def halves_around_the_dash(text: str) -> tuple[str, str]:
    """Split the excuse into the apology half and the twist half.

    The em dash is the hinge of the whole sentence: before
    it sits a plain apology, after it sits the explanation
    that reframes everything, so returning both halves lets
    the checks inspect the excuse the way a listener hears
    it, as setup first and punchline second.
    """
    if "—" not in text:
        return text, ""
    left, right = text.split("—", 1)
    return left.strip(), right.strip()


def twist_half_carries_the_past_self(text: str) -> bool:
    """Confirm the version-of-me wording lives in the twist.

    Putting the past self after the dash is what makes him
    the reveal rather than the opening claim, so this
    helper searches only the second half for that phrase
    and for the calendar that delivered his reminder.
    """
    _, right = halves_around_the_dash(text)
    lowered = right.lower()
    return "version of me" in lowered and "calendar" in lowered


def apology_half_opens_with_sorry(text: str) -> bool:
    """Confirm the first half is a direct, unadorned apology.

    An excuse that starts by explaining instead of saying
    sorry loses the room immediately, so the opening half
    is checked for the apology and for the missed deadline
    it is apologising for, in that plain order.
    """
    left, _ = halves_around_the_dash(text)
    lowered = left.lower()
    return lowered.startswith("sorry") and "missed the deadline" in lowered


def no_stock_scapegoat_is_invoked(text: str) -> bool:
    """Confirm no borrowed scapegoat appears anywhere in the line.

    Traffic jams, broken trains and sick relatives are the
    small change of deadline excuses, so this helper keeps
    a short watchlist of them and fails the entry if any
    one shows up to share the blame with the past self.
    """
    lowered = text.lower()
    watchlist = ("traffic", "train", "weather", "sick", "dog ate")
    return all(item not in lowered for item in watchlist)


def belief_in_estimates_is_the_last_idea(text: str) -> bool:
    """Confirm the sentence ends on the misplaced belief.

    The final words are the diagnosis, that the earlier
    self still believed estimates, and ending there leaves
    no room for a second excuse to dilute the first one,
    which is exactly the discipline a winning excuse needs.
    """
    return text.strip().lower().endswith("believed estimates.")


def main() -> None:
    left, right = halves_around_the_dash(ENTRY)
    assert left and right, (left, right)
    assert twist_half_carries_the_past_self(ENTRY), "twist must name the past self"
    assert apology_half_opens_with_sorry(ENTRY), "apology must open the excuse"
    assert belief_in_estimates_is_the_last_idea(ENTRY), "belief must close the sentence"
    assert no_stock_scapegoat_is_invoked(ENTRY), "no stock scapegoat may share the blame"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
