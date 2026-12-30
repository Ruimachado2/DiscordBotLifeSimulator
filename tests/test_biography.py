import engine
from engine.types import Character


def test_the_story_names_the_character_and_the_end(character: Character) -> None:
    paragraphs = engine.life_story(character, "Pat", "Fell off a chair")
    text = " ".join(paragraphs)

    assert "Pat" in text
    assert "Fell off a chair" in text
    assert paragraphs == engine.life_story(character, "Pat", "Fell off a chair")
