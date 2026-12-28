# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   quiet_town_afternoon [quiet_town/afternoon.py]: any option (next day)
# --- End of story links ---

# The town goes quiet, part three of three. They come back, and nobody
# explains. Don't.

EVENT = {
    "id": "quiet_town_evening",
    "title": "The Lights Come On",
    "description": "It's evening, and you're sitting on the wall. The geese have lined up along the kerb. They seem to be counting.\n\nThen a light goes on at the end of the road, and then the next, and the next, all the way along to you. There's a radio. There's a car. Somebody laughs, picks up a cup of tea from a wall and drinks it as if they'd only just put it down.\n\n'You all right?' they say. 'You look as if you've seen a ghost.'",
    "followup_only": True,
    "once": True,
    "options": [
        {
            "label": "Ask where they've been",
            "description": "They must know.",
            "critical_success": "They stop, and for a second there's something in their face like a very long way off. 'Nowhere,' they say, and squeeze your arm.",
            "success": "'Been?' they say. 'I've only been in the garden.' There's sand on their shoes.",
            "mild_success": "'Here,' they say. 'Where've you been?'",
            "mild_failure": "They laugh, and then they don't, and then they talk about the weather.",
            "failure": "You ask everyone. They all say 'nowhere', in just the same voice.",
            "critical_failure": "'We thought we'd agreed,' they say, 'that you wouldn't ask.'",
            "checks": {"social": 1},
            "effects": {"stress": "+XS", "intelligence": "+S"},
            "choice_sets": {"flags": ["quiet_town_over"]},
        },
        {
            "label": "Say you're fine",
            "description": "It's what people say.",
            "critical_success": "You say it, and it's true. It's never been so nice to be in somebody's way.",
            "success": "You say you're fine. They say good. The bins go out. You could cry.",
            "mild_success": "You say you're fine, a bit late.",
            "mild_failure": "You say it to the wrong person. They say they're fine too.",
            "failure": "You say it, and your voice comes out rusty.",
            "critical_failure": "You say it, and everybody on the street says it back, together, and then carries on.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "choice_sets": {"flags": ["quiet_town_over"]},
        },
        {
            "label": "Hug somebody",
            "description": "Anybody. The nearest one.",
            "critical_success": "They're surprised, and then they aren't, and then there are nine of you. Nobody says what it's for.",
            "success": "They hug you back. They smell of somewhere cold and very clean.",
            "mild_success": "It's the postman. He pats you with a parcel.",
            "mild_failure": "They're holding tea. Now you're both wearing it.",
            "failure": "They're not a hugger. You are now a street that knows that.",
            "critical_failure": "You've hugged a coat stand. It hugs you back.",
            "effects": {"happiness": "+M", "social": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "choice_sets": {"flags": ["quiet_town_over"]},
        },
        {
            "label": "Nod to the geese",
            "description": "They stayed. You'll not forget it.",
            "critical_success": "All of them nod back, down the whole length of the road. Then they're only geese again, and rude.",
            "success": "The one from the bench nods. It's the smallest nod there is.",
            "mild_success": "One of them nods. One of them bites you, but gently.",
            "mild_failure": "They've stopped counting. They look at you, and count again.",
            "failure": "They look away. Whatever it was, it's over.",
            "critical_failure": "They count you twice. They don't seem to like the answer.",
            "effects": {"happiness": "+S"},
            "sets": {"rep": {"geese": "+1"}},
            "choice_sets": {"flags": ["quiet_town_over"]},
        },
    ],
}
