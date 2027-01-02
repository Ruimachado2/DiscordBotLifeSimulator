# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_bus_shelter [bureaucracy/council_bus_shelter.py]: ring_the_town_hall on a win (in 2 to 8 days)
# May book:
#   then_council_bus_shelter [bureaucracy/then_council_bus_shelter.py]: ask_for_it_outside_your_door on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_bus_shelter, when "ring_the_town_hall" went well.

EVENT = {
    "id": "after_council_bus_shelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_bus_shelter",
        "option": "ring_the_town_hall",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Shelter Hotline",
    "description": "Your **phone call about the wandering bus shelter** got results, and the town hall has noticed you. They've rung back to ask where you'd like the bench from another street put.",
    "options": [
        {
            "label": "Advise with care",
            "description": "Walk the route, take notes",
            "critical_success": "Your bench spot catches the sun all day. Mayor {mayor} thanks you in person.",
            "success": "A sensible spot, and everyone sits on it.",
            "mild_success": "It goes in slightly crooked, but it's used.",
            "mild_failure": "You put it facing a wall.",
            "failure": "It's put in a puddle, on your word.",
            "critical_failure": "It goes across somebody's gate, and they know who said so.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "failure": {"council": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Ask for it outside your door",
            "description": "A small perk",
            "critical_success": "It arrives with a hanging basket. You have the best seat in town.",
            "success": "It's lovely to have your tea out there.",
            "mild_success": "You get it, along with everyone who likes a sit.",
            "mild_failure": "The town hall says benches are not given to people.",
            "failure": "Your neighbours hear about it and complain to you.",
            "critical_failure": "It arrives, blocks your door and you climb out of the window.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Say one call was enough",
            "description": "Your work here is done",
            "critical_success": "They respect that so deeply they send you a certificate for restraint.",
            "success": "They thank you and leave you in peace.",
            "mild_success": "They ring once more, then give up.",
            "mild_failure": "They decide silence means yes to their idea.",
            "failure": "They send the bench to you to store.",
            "critical_failure": "They put it in the road and name you on the sign.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
