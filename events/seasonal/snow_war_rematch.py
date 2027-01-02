# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   season_winter_snowed_in [seasonal/winter_snowed_in.py]: start_a_street_snow_war (in 2 to 5 days)
# --- End of story links ---

# The Truce of Number Twelve

EVENT = {
    "id": "season_snow_war_truce",
    "title": "Peace Talks for Number Twelve",
    "after": {
        "event": "season_winter_snowed_in",
        "option": "start_a_street_snow_war",
        "outcome": "any",
        "in_days": [2, 5],
    },
    "once": True,
    "description": "A paper aeroplane sticks in your hair. Since the snow war the whole street has been keeping score, and there is now a proposal for peace talks, to be held behind a wheelie bin.",
    "options": [
        {
            "label": "Lead the peace talks",
            "key": "broker_the_truce",
            "description": "Bring a flask.",
            "critical_success": "The street signs, hugs and holds a party that goes into the night.",
            "success": "Peace, with soup for all.",
            "mild_success": "A truce until the next flake.",
            "mild_failure": "Somebody brings a snowball to the talks.",
            "failure": "The talks end with everyone throwing snowballs.",
            "critical_failure": "You are declared the common enemy.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Launch a surprise attack",
            "description": "There is still a bit of slush.",
            "critical_success": "A flawless ambush. The street hails a genius and nobody even gets cold.",
            "success": "Victory. Number twelve gives up.",
            "mild_success": "You land one good one.",
            "mild_failure": "It is mostly gravel by now.",
            "failure": "You slip and attack yourself.",
            "critical_failure": "You hit the postman, who was neutral.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Ignore the aeroplane",
            "description": "It's warm in here.",
            "critical_success": "They settle it among themselves and bring you cake for staying out of it.",
            "success": "A quiet day.",
            "mild_success": "A second aeroplane follows.",
            "mild_failure": "Your silence is taken as a yes, to something.",
            "failure": "A snowball arrives through the letterbox.",
            "critical_failure": "You find the whole war has moved to your doorstep.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
