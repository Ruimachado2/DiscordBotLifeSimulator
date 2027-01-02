# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gnome_kidnapped [gnome/kidnapped.py]: enjoy_the_trip on a win (next day)
# --- End of story links ---

# What came of a night out with the gnome-nappers.

EVENT = {
    "id": "gnome_postcards",
    "title": "Wish You Were Here",
    "forms": ["gnome"],
    "after": {
        "event": "gnome_kidnapped",
        "option": "enjoy_the_trip",
        "outcome": "win",
        "in_days": 1,
    },
    "description": "The people in the house have been sent an envelope full of photos. There's you somewhere windy. There's you next to somebody's thumb, looking thoughtful. They've lined them up along the kitchen window, where you can see them.\n\nThere is one that you don't remember being taken at all.",
    "options": [
        {
            "label": "Look at the good ones",
            "description": "You take a nice picture.",
            "critical_success": "The local paper prints one. People wave over the hedge at you for a week.",
            "success": "You look happy. You were made with that face, but still.",
            "mild_success": "There's one where you look nearly tall.",
            "mild_failure": "Your hat's crooked in every single one.",
            "failure": "The sun fades you to a pale shape by noon.",
            "critical_failure": "They're taken down to make room for a calendar. The calendar is of gnomes. You're not in it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
        },
        {
            "label": "Work out the odd one",
            "description": "Where is that?",
            "critical_success": "You solve it, and it's a very good answer. You can't tell anyone, which makes it even better.",
            "success": "It's the view from the top of the hedge, and there's a wren looking into the camera. You decide to leave it at that.",
            "mild_success": "It's the back of the shed. Probably.",
            "mild_failure": "It's too blurred to tell, and you've stared at it so long that now everything is.",
            "failure": "You're nearly sure that the gnome in it isn't you.",
            "critical_failure": "It's this garden, from behind you. You can't turn round.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Dream of travelling",
            "key": "long_for_the_open_road",
            "description": "The breeze. The torch. The smell of crisps.",
            "critical_success": "You hum a travelling song, and the whole flowerbed joins in.",
            "success": "You find you've leaned a whole inch towards the gate. That's further than yesterday.",
            "mild_success": "You plan a route in your head. It passes the time.",
            "mild_failure": "The lawn seems very small today.",
            "failure": "It rains. You think about the crisps.",
            "critical_failure": "You wish so hard to travel that you get a crack.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
    ],
}
