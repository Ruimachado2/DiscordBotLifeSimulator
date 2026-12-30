# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_goose_stampede [freak_accidents/goose_stampede.py]: become_the_goose on a win (in 2 to 8 days)
# May book:
#   then_freak_goose_stampede [freak_accidents/then_freak_goose_stampede.py]: offer_them_tea_and_bread on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_goose_stampede, when "become_the_goose" went well.

EVENT = {
    "id": "after_freak_goose_stampede",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_goose_stampede",
        "option": "become_the_goose",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Delegation From the Pond",
    "description": "Since you **did your goose impression** and walked away unharmed, the geese have been thinking. Two officials are at the door with a clipboard. They want you on their census.",
    "options": [
        {
            "label": "Fill in the form as a goose",
            "description": "Honk, sign here.",
            "critical_success": "They stamp you as a Goose of Good Standing and leave a fine loaf.",
            "success": "The form is accepted. You are now, on paper, partly goose.",
            "mild_success": "It is accepted with a query about your feet.",
            "mild_failure": "They ask for a second honk as proof.",
            "failure": "You misspell your own honk and they take offence.",
            "critical_failure": "You are called up for pond duty at dawn, all week.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Explain you are a person",
            "description": "Honesty at last.",
            "critical_success": "They admire your courage and grant you honorary neighbour status, with a feather.",
            "success": "They cross you out, politely, and go.",
            "mild_success": "They put a question mark beside you.",
            "mild_failure": "They had suspected, and are hurt.",
            "failure": "They hiss and write something down with force.",
            "critical_failure": "The whole pond arrives to hear you say it again.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Offer them tea and bread",
            "description": "Hospitality first.",
            "critical_success": "They are so content that they forget the census and give you a ceremonial bow.",
            "success": "A civil tea. The clipboard stays shut.",
            "mild_success": "They take the bread and will return for the form.",
            "mild_failure": "They want a different loaf.",
            "failure": "They bring friends. Your bread does not stretch.",
            "critical_failure": "Fifty geese fill the kitchen, and something made of china does not survive.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"success": {"geese": "+1"}, "critical_success": {"geese": "+1"}},
        },
    ],
}
