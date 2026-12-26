"""The "Story links" comment at the top of each card (writer_tools/story_links.py)."""

from writer_tools.story_links import find_links, out_of_date, with_block


def card(card_id, **fields):
    options = [{"key": "stay"}, {"key": "go"}]
    return {"id": card_id, "options": options, **fields}


def test_links_are_found_from_either_end():
    """A link may be written on the earlier card (followup) or the later one (after)."""
    first = card("first", followup={"event": "second", "in_days": 1})
    third = card("third", after={"event": "second", "option": "go", "outcome": "win"})

    links = find_links([first, card("second"), third])

    assert set(links) == {("first", "second"), ("second", "third")}


def test_a_block_is_replaced_not_repeated():
    block = "\n".join(
        [
            "# --- Story links (written by writer_tools.story_links: don't edit) ---",
            "# --- End of story links ---",
        ]
    )
    once = with_block("EVENT = {}\n", block)

    assert with_block(once, block) == once
    assert with_block(once, "") == "EVENT = {}\n"


def test_story_links_are_current():
    """Each card's comment must match the cards it really books and follows."""
    stale = [file.name for file in out_of_date()]
    assert not stale, f"Run python -m writer_tools.story_links (out of date: {stale[:10]})"
