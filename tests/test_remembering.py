"""Reads are only kept inside database.remembering(), and only for one block."""

import database


def test_reads_are_kept_only_inside_the_block(character):
    database.save_person("rival", "Sam", 1, 1)

    with database.remembering():
        assert database.get_cast()["rival"]["opinion"] == 1
        database.save_person("rival", "Sam", 3, 1)
        assert database.get_cast()["rival"]["opinion"] == 1

    assert database.get_cast()["rival"]["opinion"] == 3


def test_each_question_is_kept_apart(character):
    database.save_history(1, "card", "Card", "Go", 1, 12, "Mild success", option_key="go")

    with database.remembering():
        assert database.has_happened("card", outcomes=["Mild success"])
        assert not database.has_happened("card", outcomes=["Mild failure"])
