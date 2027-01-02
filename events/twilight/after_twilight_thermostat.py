# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_thermostat [twilight/thermostat.py]: put_your_foot_down on a win (in 2 to 8 days)
# --- End of story links ---

# Follows twilight_thermostat, when "put_your_foot_down" went well.

EVENT = {
    "id": "after_twilight_thermostat",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "twilight_thermostat",
        "option": "put_your_foot_down",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "conditions": {"children": {"min": 2}},
    "title": "The Thermostat Authority",
    "description": "Word has spread that **you wouldn't give in about the thermostat** and won. The lunch club has been arguing about a radiator since autumn, and they've sent a group of people in cardigans to see you.",
    "options": [
        {
            "label": "Go and tell them the rules",
            "key": "go_and_lay_down_the_law",
            "description": "There can only be one dial.",
            "critical_success": "You settle it in a sentence. They give you a plaque and a lifetime of free lunches.",
            "success": "You pick a number and they accept it, gratefully.",
            "mild_success": "You get them to agree for every other day.",
            "mild_failure": "They agree while you're there.",
            "failure": "Both sides turn on you.",
            "critical_failure": "You turn the dial so hard that it comes off, and the hall gets as hot as a jungle.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Suggest more cardigans",
            "description": "A peaceful solution.",
            "critical_success": "Your knitting campaign is so popular that even the radiator seems warmer. Orders pour in.",
            "success": "Cardigans all round and no arguments.",
            "mild_success": "Most of them put one on.",
            "mild_failure": "One man says cardigans are how it starts.",
            "failure": "Someone's cardigan goes in the soup.",
            "critical_failure": "The cardigans become a new dispute about colour, with factions.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Stay out of it",
            "description": "One war was enough.",
            "critical_success": "They're so puzzled by your calm that they calm down too, and bring you a cake.",
            "success": "You send your regards and stay warm at home.",
            "mild_success": "You stay out, but hear about it for an hour.",
            "mild_failure": "The delegation won't leave until you decide.",
            "failure": "They decide to hold the meeting in your front room.",
            "critical_failure": "They meet in your front room, with your heating on, and they've all got opinions about it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
