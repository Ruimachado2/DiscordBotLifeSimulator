# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_freezer_thaw [weather/freezer_thaw.py]: run_them_to_a_neighbour_s_freezer on a win (in 4 to 12 days)
# --- End of story links ---

# Complaints From Next Door's Freezer

EVENT = {
    "id": "wx_freezer_lodgers",
    "after": {
        "event": "wx_freezer_thaw",
        "option": "run_them_to_a_neighbour_s_freezer",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "once": True,
    "title": "Complaints From Next Door's Freezer",
    "description": "The neighbour who took in your tiny family is at your door with a carrier bag. 'Your people,' they say, 'have had a baby, held a dance and taken over the bottom drawer.'",
    "options": [
        {
            "label": "Make peace in the drawer",
            "key": "broker_a_drawer_treaty",
            "description": "Peas on one side, people on the other.",
            "critical_success": "A border is agreed, a tiny flag goes up and your neighbour is "
            "made honorary mayor. They're thrilled with you.",
            "success": "Everyone agrees to the middle shelf as neutral ground. Your neighbour "
            "calms right down.",
            "mild_success": "A treaty is signed, apart from the waffles.",
            "mild_failure": "The talks stall over a fish finger.",
            "failure": "The tiny people walk out and your neighbour says you ran the meeting badly.",
            "critical_failure": "You shut the drawer on the people who came to talk. Nobody is speaking to you, at either size.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {
                "failure": {"neighbours": "-1"},
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
            },
        },
        {
            "label": "Take them home again",
            "description": "Your power is back on.",
            "critical_success": "They ride home in style and leave your neighbour a tiny gold coin. It makes your neighbour very friendly, and one comes your way too.",
            "success": "They're glad to be back, and your neighbour is even happier.",
            "mild_success": "Most of them come home. The dancers stay.",
            "mild_failure": "They won't leave until the party's over, which is Friday.",
            "failure": "You carry them home and one of them is sick on the peas.",
            "critical_failure": "You drop the lot in the hall and buy your neighbour a new bag "
            "of everything.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_failure": {"neighbours": "-1"},
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
            },
        },
        {
            "label": "Say they're not yours",
            "description": "Legally, they're weather.",
            "critical_success": "Your neighbour considers this, agrees, and grows extremely fond "
            "of them.",
            "success": "A long look, a sigh, and the carrier bag goes home again.",
            "mild_success": "Your neighbour accepts it for now.",
            "mild_failure": "Your neighbour leaves the bag on your step.",
            "failure": "A tiny voice from the bag says it knows you very well.",
            "critical_failure": "They move back into your freezer on their own and change the "
            "light bulb to a disco one.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
            "standing": {
                "mild_failure": {"neighbours": "-1"},
                "critical_success": {"neighbours": "+1"},
            },
        },
    ],
}
