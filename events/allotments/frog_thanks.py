# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_frog_pond [allotments/frog_pond.py]: join_the_frogs on a win (in 3 to 9 days)
# --- End of story links ---

# A Delegation From Plot Nine

EVENT = {
    "id": "allot_frog_thanks",
    "title": "A Delegation From Plot Nine",
    "after": {
        "event": "allot_frog_pond",
        "option": "join_the_frogs",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "description": "There is a knock, low down. Three frogs from the pond on Plot Nine are on your step with a large pond leaf. On it, as thanks for sitting with them, is something wrapped in wet newspaper.",
    "options": [
        {
            "label": "Unwrap it politely",
            "description": "With both hands.",
            "critical_success": "An old tin of coins from the bottom of the pond. The frogs insist.",
            "success": "A very smooth stone and a little money that has been underwater for years.",
            "mild_success": "A bottle top. It is clearly the good one.",
            "mild_failure": "The newspaper falls to bits and whatever it was hops off.",
            "failure": "You pull a face at the smell. They see it.",
            "critical_failure": "You drop it on the smallest frog.",
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "sets": {"rep": {"frogs": "+1"}},
            "failure_sets": {"rep": {"frogs": "-1"}},
        },
        {
            "label": "Ask them in",
            "description": "Run a shallow bath.",
            "critical_success": "A lovely evening. They leave at sunrise, having fixed nothing but cheered you up enormously.",
            "success": "They enjoy the bath and you enjoy the company.",
            "mild_success": "A short, damp visit.",
            "mild_failure": "They stay far longer than you meant.",
            "failure": "The bath overflows and the floor never quite recovers.",
            "critical_failure": "They send for the other two hundred.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say it was nothing",
            "description": "Modest, on the step.",
            "critical_success": "The frogs are so moved that they sing under your window, quite well.",
            "success": "They nod, leave the parcel and go.",
            "mild_success": "They take you at your word and take the parcel home.",
            "mild_failure": "A long silence, down at frog height.",
            "failure": "Nothing? They sat in that pond for weeks. They leave.",
            "critical_failure": "Word goes round the pond that you thought it was nothing.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
