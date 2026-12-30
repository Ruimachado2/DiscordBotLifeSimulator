# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_street_lamp [bureaucracy/council_street_lamp.py]: throw_a_disco_under_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_street_lamp, when "throw_a_disco_under_it" went well.

EVENT = {
    "id": "after_council_street_lamp_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_street_lamp",
        "option": "throw_a_disco_under_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Lamp Takes Requests",
    "description": "Ever since your disco under it, the lamp post has been **blinking in time**. Tonight it's flashing something suspiciously like a waltz, straight at your window.",
    "options": [
        {
            "label": "Go out and waltz",
            "description": "It would be rude not to",
            "critical_success": "The lamp glows gold and couples drift out from every door. Someone passes a hat round for you.",
            "success": "A sweet, slow dance in the lamplight.",
            "mild_success": "You dance with a wheelie bin, which leads badly.",
            "mild_failure": "It changes to a polka without warning.",
            "failure": "You twirl into the post.",
            "critical_failure": "The bulb blows at the big finish and the council charges you for it.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Decode the blinks",
            "description": "Get a notebook",
            "critical_success": "It's spelling out where someone dropped a purse in 1990. The reward is generous.",
            "success": "It's mostly 'thank you', over and over.",
            "mild_success": "You get one word: 'again'.",
            "mild_failure": "You decode a long list of its complaints.",
            "failure": "You fill the notebook and it makes no sense.",
            "critical_failure": "You stay up three nights and fall asleep on the pavement.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Draw the curtains",
            "description": "No encores",
            "critical_success": "The lamp takes the hint and switches to a soft lullaby glow. Best sleep in ages.",
            "success": "Darkness, mostly.",
            "mild_success": "The beat comes round the edges.",
            "mild_failure": "It blinks faster.",
            "failure": "A neighbour asks you to make it stop, as you started it.",
            "critical_failure": "It blinks through your dreams and you wake doing the hokey cokey into the wardrobe.",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}
