# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_dear_the_occupier [bureaucracy/dear_the_occupier.py]: write_back_sarcastically on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_dear_the_occupier, when "write_back_sarcastically" went well.

EVENT = {
    "id": "after_admin_dear_the_occupier_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_dear_the_occupier",
        "option": "write_back_sarcastically",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Letter Writer",
    "description": "Your sarcastic reply ended the 'Occupier' problem. A neighbour has arrived with a carrier bag of **unanswered letters** and begs you to write theirs.",
    "options": [
        {
            "label": "Write them all",
            "description": "Sharpen the pencil",
            "critical_success": "Every case is dropped within the week. Your neighbour insists on paying you properly.",
            "success": "The replies land beautifully. You're thanked with a cake.",
            "mild_success": "Most go well. One gets a very cold answer.",
            "mild_failure": "One joke is taken literally.",
            "failure": "You put the wrong address on the lot.",
            "critical_failure": "The council matches the handwriting and reopens your own file.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Charge per letter",
            "description": "Wit has its price",
            "critical_success": "Word spreads. You have a queue at the door and a jar full of coins.",
            "success": "A tidy little sideline for an evening.",
            "mild_success": "They pay, mostly in coppers.",
            "mild_failure": "They expect a discount for puns.",
            "failure": "The client doesn't find it funny and won't pay.",
            "critical_failure": "Your client's reply goes so badly that you have to cover their penalty.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Teach them to do it",
            "description": "Give them the pencil",
            "critical_success": "Your neighbour turns out to be savagely funny. You've unleashed something wonderful.",
            "success": "They write a decent one on the second go.",
            "mild_success": "They manage one slightly rude line, which is a start.",
            "mild_failure": "They keep apologising in every draft.",
            "failure": "They post the rude practice copy.",
            "critical_failure": "They write one about you and send it to the council for fun.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
    ],
}
