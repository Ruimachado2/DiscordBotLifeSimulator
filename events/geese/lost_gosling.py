# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_lost_gosling [geese/after_geese_lost_gosling.py]: entertain_it_until_someone_comes on a win (in 2 to 8 days)
# --- End of story links ---

# A gosling has wandered off and latched on.

EVENT = {
    "id": "geese_lost_gosling",
    "title": "A Very Small Official",
    "description": "A fluffy gosling in a tiny rosette has started following you down the street. It seems to believe you are in charge.\n\nSomewhere, you can be sure, a great many geese are looking for it.",
    "options": [
        {
            "label": "Find its family",
            "key": "find_its_people",
            "description": "Before they find you.",
            "critical_success": "You deliver it safe to the Assembly. They declare the day a holiday and you its hero, and you float home happier than you can remember being.",
            "success": "A frantic goose gathers it up, then turns and bows very low to you.",
            "mild_success": "You get it home, after a long walk and many stops.",
            "mild_failure": "It takes all day and it bites you twice.",
            "failure": "You arrive just as the search party sets out. At first they think the worst of you, and only later the best.",
            "critical_failure": "You walk the wrong way for hours. By the time you're found, it looks very like kidnapping.",
            "conduct": "kind",
            "checks": {"intelligence": 1},
            "sets": {"rep": {"geese": "+2"}},
            "critical_success_effects": {"happiness": 40},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Entertain it until someone comes",
            "description": "Peekaboo works on anything.",
            "critical_success": "When its people arrive it's giggling. They ask you, formally, to be its honorary aunt or uncle.",
            "success": "You have a lovely half hour, and its family is grateful.",
            "mild_success": "It's unimpressed but unharmed.",
            "mild_failure": "It learns a rude word from a passer-by while in your care.",
            "failure": "It falls asleep in your hat and you aren't allowed to move until dusk.",
            "critical_failure": "It learns to copy your walk. Its family finds this very rude.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Hide behind a bin until it goes away",
            "description": "This looks like big trouble.",
            "critical_success": "It finds a passing goose by itself and never mentions you.",
            "success": "It loses interest and wanders towards the honking.",
            "mild_success": "It finds you, but gets bored in the end.",
            "mild_failure": "It finds you and cheeps. Loudly.",
            "failure": "Its whole family finds you crouched behind a bin, hiding from a baby.",
            "critical_failure": "You're reported for abandoning an official. There are posters.",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
