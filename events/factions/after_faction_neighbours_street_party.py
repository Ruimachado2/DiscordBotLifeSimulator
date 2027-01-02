# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_neighbours_street_party [factions/neighbours_street_party.py]: run_the_barbecue on a win (in 2 to 8 days)
# --- End of story links ---

# Follows faction_neighbours_street_party, when "run_the_barbecue" went well.

EVENT = {
    "id": "after_faction_neighbours_street_party",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_neighbours_street_party",
        "option": "run_the_barbecue",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Keeper of the Tongs",
    "description": "You **ran the barbecue** at your own party and the street was delighted with you. This morning the tongs arrived at your door, wrapped in a tea towel, with a note. A christening lunch needs you.",
    "options": [
        {
            "label": "Accept the tongs",
            "description": "With great power comes great responsibility.",
            "critical_success": "It's a feast. The family insists on paying you, and the baby claps.",
            "success": "A happy lunch with nothing burnt that matters.",
            "mild_success": "Some sausages are dark, but nobody goes hungry.",
            "mild_failure": "The coals won't light and everyone eats crisps.",
            "failure": "You serve the veggie burgers on the meat side and hear about it.",
            "critical_failure": "The gazebo goes up in flames, politely, and you're replacing it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Train an apprentice",
            "description": "The next generation of tongs.",
            "critical_success": "Your pupil is brilliant, and you spend the day in a deckchair being brought food.",
            "success": "They learn fast and you only step in once.",
            "mild_success": "They do well apart from the onions.",
            "mild_failure": "They turn everything every four seconds.",
            "failure": "They drop the lot and look to you.",
            "critical_failure": "They take all your secrets and set up a rival barbecue, with a queue.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Hand them back",
            "description": "Retire undefeated.",
            "critical_success": "Your farewell is so gracious that they give you a hamper anyway.",
            "success": "They understand. Your legend stays spotless.",
            "mild_success": "They accept, with big sad eyes.",
            "mild_failure": "You're asked to 'just supervise', all day.",
            "failure": "They're hurt and the tongs keep reappearing.",
            "critical_failure": "The new cook poisons nobody but burns everything, and you're blamed for leaving.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
