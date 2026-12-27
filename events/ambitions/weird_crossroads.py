# Halfway to the bottom of it: tell anyone? Booked by engine/ambitions.py.

EVENT = {
    "id": "ambition_weird_crossroads",
    "followup_only": True,
    "conditions": {"flags": ["ambition_weird"]},
    "title": "The Door Behind the Boiler",
    "description": (
        "You weren't looking for it, which is probably why you found it: a small green door "
        "behind the boiler in the library basement. It's warm to the touch. There are three "
        "sorts of footprint outside it, and one of them's yours.\n\n"
        "Something on the other side stops talking. **Whatever you pick will stick, however the "
        "dice fall.**"
    ),
    "options": [
        {
            "label": "Go in",
            "description": "You can't come back out quite the same.",
            "critical_success": "You go in. You're there for a year or a minute, and they're very pleased to see you. You come out knowing one true thing, and it doesn't hurt at all.",
            "success": "You go in. You can't remember most of it, but your watch now runs backwards and you've never been so sure of yourself.",
            "mild_success": "You go in, and there's a queue. You're given a ticket and a biscuit, and you come out with a slight glow.",
            "mild_failure": "It's a cupboard. It's a cupboard for a surprisingly long time. Something about you is different by the end of it.",
            "failure": "You go in and fall a short way, for several hours. You land in the library car park, a little rearranged.",
            "critical_failure": "They were in the middle of something. They tidy you up as well as they can and send you home in a taxi. Not everything has gone back in the right place.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": "+M"},
            "choice_sets": {"flags": ["mut_random"]},
        },
        {
            "label": "Knock, and wait to be asked",
            "description": "Whoever they are, they'll have manners. Everyone here does.",
            "critical_success": "Somebody small and extremely old opens the door, says 'at last', and gives you tea. Grizelda herself is mentioned, fondly. You're to come again.",
            "success": "The door opens a crack and a hand gives you a flower. You're told that She likes people who knock.",
            "mild_success": "A note comes out from under the door. It says 'not today, but thank you, nobody ever knocks'.",
            "mild_failure": "Nobody comes, but somebody on the other side knocks back, twice, politely. It's been noted.",
            "failure": "You wait three hours. Nothing happens, except that your shoelaces have been tied for you, beautifully.",
            "critical_failure": "You knock, and the whole library knocks back. The librarian asks you to leave. A small voice behind the boiler says 'lovely manners, though'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"rep": {"goddess": "+3"}},
        },
        {
            "label": "Report it to the council",
            "description": "There must be a form for this.",
            "critical_success": "There's a form for exactly this. The clerk is thrilled: nobody has ever needed it. You're thanked, and the door is painted to match the wall.",
            "success": "The council sends a man with a clipboard. He goes in, comes out, and signs it off as 'a door'.",
            "mild_success": "The council says that it's already aware of the door, and that it's very pleased you are too.",
            "mild_failure": "Your report is filed under 'plumbing'. Someone at the town hall was grateful, though. Someone behind the door wasn't.",
            "failure": "By the time the inspector comes there's no door, only a warm bit of wall. He's kind about it. The wall isn't.",
            "critical_failure": "The inspector goes in and doesn't come out until spring, tanned. The council promotes him. Something behind the boiler has written your name on the wall, very small.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "choice_sets": {"rep": {"council": "+3", "goddess": "-2"}},
        },
    ],
}
