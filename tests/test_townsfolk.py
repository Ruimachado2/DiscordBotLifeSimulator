"""Town jobs change hands for one life, and the cards follow."""

import database
import engine
from engine.data.posts import POSTS


def test_each_post_has_its_first_holder_until_changed(character):
    for post, (flag, first, successor) in POSTS.items():
        assert engine.name_values(database.get_character())[post] == first
        database.set_character(flags=[flag])
        assert engine.name_values(database.get_character())[post] == successor
