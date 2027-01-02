# The Goth Phase

EVENT = {
    "id": "rebel_goth_phase",
    "stages": ["teen", "young_adult"],
    "title": "The Goth Phase",
    "description": (
        "You've gone goth. Black clothes, black lipstick, black moods. You "
        "are very good at it. Possibly too good.\n\n"
        "A bat has started following you everywhere. Last night, three pale "
        "strangers in long coats knocked on the door and asked, politely, "
        "whether you'd like to come to a 'gathering' in the old crypt."
    ),
    "options": [
        {
            "label": "Go to the crypt gathering",
            "description": "It's probably just a book club. With coffins.",
            "critical_success": "It's a very civilised gathering of vampires. They adore your eyeliner, give you a cape and promise never to bite you.",
            "success": "Fascinating people. Very old, but fascinating. They nervously offer you a glass of squash.",
            "mild_success": "The gathering is mostly sitting in the dark sighing. You're good at that.",
            "mild_failure": "They politely ask you to leave when you mention you like garlic bread.",
            "failure": "The door locks behind you. You spend the night arguing about poetry with a man called Lord Hesketh.",
            "critical_failure": "It's not a book club. You were the refreshments.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "sets": {"rep": {"vampires": "+2"}},
            "deadly": "Was the refreshments at a crypt gathering",
        },
        {
            "label": "Be even gloomier than the bat",
            "key": "out_brood_the_bat",
            "description": "Stare at it until one of you blinks.",
            "critical_success": "The bat blinks first, bows its little head and becomes your loyal friend. Nobody is more goth than you.",
            "success": "The bat respects you now. It perches on your shoulder at lunch.",
            "mild_success": "It's a draw. You and the bat agree to be gloomy together.",
            "mild_failure": "You blink first. The bat looks smug for a mammal.",
            "failure": "The bat calls its friends. All of them.",
            "critical_failure": "You stare for so long you fall asleep upside down in the garden shed. The bats think you're one of them now.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"pets": "+1"},
        },
        {
            "label": "Go back to pastel colours",
            "description": "The dark is getting a bit too real.",
            "critical_success": "Your sunshine-yellow comeback outfit is a triumph. The bat leaves a little note saying it's proud of you.",
            "success": "Pink jumper, clean face, no bats. You feel lighter.",
            "mild_success": "The bat still follows you, but it looks confused now.",
            "mild_failure": "Your goth friends hold a small funeral for your old self.",
            "failure": "The pastel jumper doesn't fit and everyone asks if you're feeling all right.",
            "critical_failure": "The vampires take it personally. They leave a disappointed note. It's written in something red.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Write a very long sad poem",
            "key": "write_an_extremely_long_sad_poem_about_it",
            "description": "Fourteen pages. In red ink.",
            "critical_success": "It's published in a real magazine. They spell your name right and everything.",
            "success": "A dark masterpiece. A librarian reads it, gives it an A and looks a bit worried.",
            "mild_success": "It's good in places. The rhyme 'sorrow' and 'tomorrow' appears eleven times.",
            "mild_failure": "Your little brother finds it and performs it at dinner.",
            "failure": "The poem is so sad the bat leaves you.",
            "critical_failure": "The poem is so gloomy it gets you sent to a counsellor, who also cries.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S", "academics": "+S"},
            "failure_effects": {"happiness": "-S", "academics": "-S"},
        },
    ],
}
