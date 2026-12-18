"""
The writers' tools: the checker, the scaffold, the story map, the flag
search, and playing a story from the playtester.
"""

import copy
from pathlib import Path

import pytest

import engine
import events
from events import story_files
from playtester import story_run
from writer_tools import flags, new_story, story_map
from writer_tools.analysis import (
    chain_findings,
    flag_findings,
    flag_index,
    friendly,
    game_cards,
    path_findings,
    read_file,
    registered,
    vocabulary,
)
from writer_tools.check_story import check_file

EXAMPLE = story_files.STORIES_DIR / "_example_story.yaml"


def write(tmp_path: Path, name: str, text: str) -> Path:
    folder = tmp_path / "stories"
    folder.mkdir(exist_ok=True)
    path = folder / name
    path.write_text(text, encoding="utf-8")
    return path


def example(tmp_path: Path, **replacements: str) -> Path:
    text = EXAMPLE.read_text(encoding="utf-8")

    for old, new in replacements.items():
        assert old.replace("__", " ") in text, old
        text = text.replace(old.replace("__", " "), new, 1)

    return write(tmp_path, "draft.yaml", text)


def messages(path: Path, level: str | None = None) -> list[str]:
    story = read_file(path)
    return [
        f"{f.where}: {f.message}" for f in check_file(story) if level is None or f.level == level
    ]


def test_the_template_story_is_clean(tmp_path: Path) -> None:
    assert messages(example(tmp_path), "error") == []
    assert messages(example(tmp_path), "warning") == []


def test_a_typo_gets_a_hint(tmp_path: Path) -> None:
    path = example(tmp_path, **{"checks: { social: 1 } # stats": "checks: { socail: 1 } # stats"})

    errors = messages(path, "error")

    assert any("unknown stat 'socail'" in e and "Did you mean 'social'" in e for e in errors)


def test_an_unknown_card_in_after_suggests_the_short_name(tmp_path: Path) -> None:
    path = example(tmp_path, **{"event: found # a card": "event: fond # a card"})

    assert any("unknown event 'fond'" in e and "'found'" in e for e in messages(path, "error"))


def test_yaml_mistakes_name_the_file_and_card(tmp_path: Path) -> None:
    path = example(
        tmp_path, **{"          failure: The clerk sighs": "          failur: The clerk sighs"}
    )

    errors = messages(path, "error")

    assert any("stories/draft.yaml" in e and "unknown outcome 'failur'" in e for e in errors)
    assert any("needs a text for failure" in e for e in errors)


def test_a_flag_nobody_gives_is_a_warning_with_a_hint(tmp_path: Path) -> None:
    path = example(
        tmp_path, **{"flags: [has_green_umbrella] # needs": "flags: [has_green_umbrela] # needs"}
    )

    warnings = messages(path, "warning")

    assert any(
        "has_green_umbrela" in w and "Did you mean 'has_green_umbrella'" in w for w in warnings
    )


def test_a_card_that_needs_a_flag_its_branch_never_gives_is_a_warning(tmp_path: Path) -> None:
    path = example(
        tmp_path,
        **{
            "        failure_sets: { flags: [has_green_umbrella] } # happens on any failure. You kept it either way, so both.\n": ""
        },
    )

    warnings = messages(path, "warning")

    assert any("follows a loss on 'keep_it'" in w and "failure_sets" in w for w in warnings)


def test_a_card_nothing_leads_to_is_a_warning(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    start = text.index("    after:\n      event: found\n      option: keep_it")
    end = text.index("    when:\n      flags: [has_green_umbrella]")
    path = write(tmp_path, "draft.yaml", text[:start] + "    followup_only: true\n" + text[end:])

    assert any("nothing leads to this card" in w for w in messages(path, "warning"))


def test_the_text_may_not_name_a_partner_the_card_never_checks(tmp_path: Path) -> None:
    path = example(
        tmp_path,
        **{
            "description: You have earned this.": 'description: "{partner} says you have earned this."'
        },
    )

    assert any("{partner}" in w for w in messages(path, "warning"))


def test_an_id_the_game_already_uses_is_refused(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8").replace("story: example_umbrella", "story: heist", 1)
    text = text.replace("  - id: found", "  - id: the_offer", 1).replace(
        "event: found", "event: the_offer"
    )
    path = write(tmp_path, "draft.yaml", text)

    assert any("already has this id" in e for e in messages(path, "error"))


def test_friendly_removes_code_file_names_and_adds_hints() -> None:
    words = vocabulary(game_cards(), [])

    assert friendly("x: unknown field 'wieght' (see engine/types.py)", words).endswith(
        "Did you mean 'weight'?"
    )
    assert "engine/" not in friendly("x: unknown field 'wieght' (see engine/types.py)", words)


def test_findings_on_a_game_chain_are_quiet() -> None:
    heist = [card for card in events.EVENTS if card["category"] == "heist"]

    assert [f for f in chain_findings(heist, game_cards()) if f.level != "note"] == []
    assert path_findings(heist, game_cards()) == []
    assert flag_findings(heist, game_cards()) == []


def test_the_flag_index_says_who_gives_takes_and_needs_a_flag() -> None:
    use = flag_index(game_cards())["heist_inside_man"]

    assert use.sets == ["heist_the_crew"]
    assert "heist_the_getaway" in use.clears
    assert "heist_the_night" in use.needs


def test_the_flag_search_finds_by_part_of_a_name(capsys: pytest.CaptureFixture[str]) -> None:
    assert flags.main(["inside_man"]) == 0
    assert "given by: heist_the_crew" in capsys.readouterr().out
    assert flags.main(["no_such_flag_anywhere"]) == 1


def test_a_new_story_is_a_draft_that_passes_the_checks(tmp_path: Path) -> None:
    text = new_story.new_story_text("the_lost_dog", EXAMPLE.read_text(encoding="utf-8"))
    path = write(tmp_path, "_the_lost_dog.yaml", text)

    assert text.startswith("# DRAFT: the_lost_dog")
    assert "story: the_lost_dog" in text
    assert "A TEMPLATE STORY" not in text
    assert messages(path, "error") == []
    assert next(c["id"] for c in read_file(path).cards) == "the_lost_dog_found"


def test_the_scaffold_refuses_bad_and_taken_names(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(story_files, "STORIES_DIR", tmp_path)

    assert new_story.main(["Bad Name"]) == 1
    assert new_story.main(["good_name"]) == 0
    assert (tmp_path / "_good_name.yaml").exists()
    assert new_story.main(["good_name"]) == 1
    assert "already" in capsys.readouterr().out


def test_the_story_map_draws_branches_and_gaps(tmp_path: Path) -> None:
    page = story_map.render(read_file(example(tmp_path)))

    assert "flowchart TD" in page
    assert (
        'example_umbrella_found -->|"hand_in · win, 2 days later"| example_umbrella_thank_you'
        in page
    )
    assert (
        "| `example_umbrella_found` | Hand it in (`hand_in`) | `example_umbrella_thank_you` | (story ends) |"
        in page
    )
    assert "`has_green_umbrella`" in page


def test_the_story_map_shows_what_a_card_needs_to_have_happened(tmp_path: Path) -> None:
    card = copy.deepcopy(engine.RAW_EVENTS["heist_the_night"])

    edges = story_map.edges_of([card])

    assert any(dashed for _, _, _, dashed in edges) or not card.get("conditions", {}).get(
        "happened"
    )


def test_a_game_chain_has_arrows_from_after_and_followups() -> None:
    heist = [card for card in events.EVENTS if card["category"] == "heist"]
    edges = story_map.edges_of(heist)

    assert ("heist_the_offer", "heist_the_crew", "sign_up · any, 1 day later", False) in edges


def test_the_path_is_read_as_options_and_dice() -> None:
    assert story_run.parse_path("1:win, 2, 3:loss ,4:20") == [(1, 17), (2, None), (3, 3), (4, 20)]

    with pytest.raises(ValueError):
        story_run.parse_path("1:25")


def test_a_story_can_be_played_branch_by_branch(
    game: None, capsys: pytest.CaptureFixture[str]
) -> None:
    story_run.play_story("heist", "1:win, 1:win", [])

    out = capsys.readouterr().out

    assert "Gary Has a Plan" in out
    assert "Assembling the Crew" in out
    assert "You pick 1: Sign up" in out


def test_a_card_that_cant_happen_says_why(game: None, capsys: pytest.CaptureFixture[str]) -> None:
    story_run.play_story("toaster_moves_in", "", [])

    out = capsys.readouterr().out

    assert "toaster_moves_in can't happen to this character: needs flag pet_toaster" in out
    assert "played anyway" in out


def test_an_unknown_story_is_an_error() -> None:
    with pytest.raises(ValueError, match="no story or card called"):
        story_run.find_cards("no_such_story")


def test_flags_are_grouped_into_files_by_concept() -> None:
    from writer_tools import flags_doc

    pages = flags_doc.render()
    heist = pages["heist.md"]

    # A card's flags go with its category; each family goes with its own file.
    assert "| `heist_inside_man` |  | `heist_the_crew` |" in heist
    assert "`pet_toaster`" in pages["sentient_toaster.md"]
    assert "Humiliated" in pages["moods.md"] and "`mood_humiliated`" in pages["moods.md"]
    assert "Bad knee: Clicks on the stairs" in pages["injuries.md"]
    assert "| the game |" in pages["set_by_the_game.md"]
    assert "heist_inside_man" not in pages["moods.md"]


def test_every_flag_is_in_exactly_one_file_and_the_index_lists_the_files() -> None:
    from writer_tools import flags_doc

    pages = flags_doc.render()
    wanted = set(flag_index(game_cards())) | set(flags_doc.meanings())
    listed = [
        line.split("`")[1]
        for name, text in pages.items()
        if name != "README.md"
        for line in text.splitlines()
        if line.startswith("| `")
    ]

    assert sorted(listed) == sorted(wanted)
    assert "[Heist](heist.md)" in pages["README.md"]
    assert f"{len(wanted)} flags in {len(pages) - 1} files" in pages["README.md"]


def test_writing_the_pages_replaces_old_files(tmp_path: Path) -> None:
    from writer_tools import flags_doc

    folder = tmp_path / "flags"
    folder.mkdir()
    (folder / "gone_concept.md").write_text("old", encoding="utf-8")

    names = flags_doc.write_pages(folder)

    assert "heist.md" in names and "README.md" in names
    assert not (folder / "gone_concept.md").exists()
    assert (folder / "heist.md").read_text(encoding="utf-8").startswith("# Heist flags")


def test_a_story_file_gets_a_flags_file_of_its_own(tmp_path: Path) -> None:
    from writer_tools import flags_doc

    story = read_file(example(tmp_path))

    with registered(story.cards):
        flags_in = {
            flags_doc.concept_of(flag, use)[0]: flag
            for flag, use in flag_index(story.cards).items()
            if use.sets
        }

    assert flags_in == {"example_umbrella": "has_green_umbrella"}


def test_the_flag_search_says_which_file_a_flag_is_in(capsys: pytest.CaptureFixture[str]) -> None:
    assert flags.main(["inside_man"]) == 0
    assert "listed in: docs/flags/heist.md" in capsys.readouterr().out
