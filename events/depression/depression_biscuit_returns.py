# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   depression_dog_next_door [depression/dog_next_door.py]: take_biscuit_to_the_park, sit_in_the_garden_with_biscuit on a win (in 8 to 20 days)
# --- End of story links ---

# Biscuit Remembers
# The dog next door hasn't forgotten the walk.

EVENT = {
    "id": "depression_biscuit_returns",
    "once": True,
    "after": [
        {
            "event": "depression_dog_next_door",
            "option": "take_biscuit_to_the_park",
            "outcome": "win",
            "in_days": [8, 20],
        },
        {
            "event": "depression_dog_next_door",
            "option": "sit_in_the_garden_with_biscuit",
            "outcome": "win",
            "in_days": [8, 20],
        },
    ],
    "title": "Biscuit Is at the Door",
    "description": "Scratch, scratch. It's Biscuit from next door, lead in his mouth, having let himself out.\n\nHis owner's knee is better now. Biscuit doesn't care. He has decided that Tuesdays are for you.",
    "options": [
        {
            "label": "Make it a regular thing",
            "description": "Tuesdays are Biscuit days.",
            "critical_success": "Every Tuesday now, you, Biscuit and the long way round. People at the park know you by name.",
            "success": "You agree a day with his owner. It's something solid in the week.",
            "mild_success": "You manage most Tuesdays. Biscuit forgives the others.",
            "mild_failure": "The first Tuesday it pours, and you both regret it.",
            "failure": "Biscuit rolls in something on the first outing.",
            "critical_failure": "Biscuit slips the lead and you spend the afternoon shouting a biscuit's name in public.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "sets": {"gloom": "-4"},
        },
        {
            "label": "Throw a ball for ten minutes",
            "description": "Small and manageable.",
            "critical_success": "Ten minutes becomes an hour and you laugh out loud at least twice.",
            "success": "He brings it back every time. It's very reassuring.",
            "mild_success": "He brings it back once and then lies down on it.",
            "mild_failure": "The ball goes over the fence on throw two.",
            "failure": "He knocks you over in his joy.",
            "critical_failure": "The ball goes through the kitchen window.",
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+S", "stress": "-M"},
            "difficulty": "easy",
            "sets": {"gloom": "-2"},
        },
        {
            "label": "Walk him home",
            "description": "Not today, pal.",
            "critical_success": "His owner insists you stay for soup, and it's exactly what you needed.",
            "success": "A short chat on the doorstep and a tail wag to see you off.",
            "mild_success": "Biscuit looks back at you the whole way down the path.",
            "mild_failure": "Nobody's home, so he stays and sighs at you.",
            "failure": "He refuses to move and has to be carried.",
            "critical_failure": "He escapes again, twice, before midnight.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
        },
    ],
}
