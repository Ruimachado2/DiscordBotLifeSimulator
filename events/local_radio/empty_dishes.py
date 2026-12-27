# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_the_ham [local_radio/the_ham.py]: feed_the_whole_street on a win (in 2 to 8 days)
# May book:
#   radio_supper_tradition [local_radio/supper_tradition.py]: hold_a_second_street_supper on a win (in 20 to 35 days)
# --- End of story links ---

# The Dishes Come Back

EVENT = {
    "id": "radio_empty_dishes",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "The Dishes Come Back",
    "after": {
        "event": "radio_the_ham",
        "option": "feed_the_whole_street",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "description": "Ever since the great ham supper, the street has felt it owes you. Plates keep coming back to your step, and none of them is empty.",
    "options": [
        {
            "label": "Eat everything offered",
            "description": "It would be rude not to.",
            "critical_success": "Nine households, nine puddings, not one bad one. You have never felt so loved.",
            "success": "A week of other people's suppers. Delicious.",
            "mild_success": "Mostly lovely. One dish is a mystery.",
            "mild_failure": "Three fish pies arrive on the same evening.",
            "failure": "The mystery dish was last week's.",
            "critical_failure": "You're too full to get up when the next one knocks.",
            "effects": {
                "health": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Hold a second street supper",
            "description": "Put them all on one table.",
            "critical_success": "It becomes a tradition, named after you, and someone passes a hat round for your trouble.",
            "success": "Tables out, everyone happy. The neighbours think you're marvellous.",
            "mild_success": "A fair turnout and a lot of washing up.",
            "mild_failure": "Everybody brought coleslaw.",
            "failure": "It rains on the trifles.",
            "critical_failure": "An argument about whose casserole dish is whose lasts into the night.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Put up a 'no more' notice",
            "description": "Kindly worded.",
            "critical_success": "It's such a charming notice that they leave flowers instead.",
            "success": "The deliveries stop and nobody is hurt.",
            "mild_success": "They stop, apart from one determined flan.",
            "mild_failure": "They think it's about somebody else.",
            "failure": "The wording is taken badly.",
            "critical_failure": "They bring cakes to apologise.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
