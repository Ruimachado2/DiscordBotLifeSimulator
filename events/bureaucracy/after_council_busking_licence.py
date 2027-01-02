# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_busking_licence [bureaucracy/council_busking_licence.py]: argue_for_the_freedom_of_humming on a win (in 2 to 8 days)
# May book:
#   then_council_busking_licence [bureaucracy/then_council_busking_licence.py]: lead_a_whistle_in on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_busking_licence, when "argue_for_the_freedom_of_humming" went well.

EVENT = {
    "id": "after_council_busking_licence",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_busking_licence",
        "option": "argue_for_the_freedom_of_humming",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Champion of the Hum",
    "description": "Since you **stood up for humming** by the war memorial and made a real impression, the town's whistlers have come to you. They want the same defence.",
    "options": [
        {
            "label": "Lead a whistle-in",
            "description": "Outside the town hall at noon",
            "critical_success": "The sound is so lovely that Mayor {mayor} comes out in slippers and grants whistling on the spot.",
            "success": "A cheerful demonstration and a promise in writing.",
            "mild_success": "A few turn up and a new rule is considered.",
            "mild_failure": "Nobody can pick a tune.",
            "failure": "Forty whistles at once sets off every dog in town.",
            "critical_failure": "The whistling summons something with a lot of feathers and no patience.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {
                "success": {"council": "-1"},
                "critical_failure": {"geese": "-1", "council": "-1"},
            },
        },
        {
            "label": "Write it up properly",
            "description": "A polite paper on whistling",
            "critical_success": "The clerk says it's the best thing on her desk in years and writes a special rule to allow whistling herself.",
            "success": "Your paper is accepted and whistlers send biscuits.",
            "mild_success": "It's accepted for whistling on weekdays.",
            "mild_failure": "It's filed under 'kettles'.",
            "failure": "It comes back with red pen all over.",
            "critical_failure": "Your paper is used to ban whistling more precisely.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Stick to humming",
            "description": "One cause is plenty",
            "critical_success": "The whistlers respect your purity and form their own movement, naming you patron.",
            "success": "They nod and go off to practise their arguments.",
            "mild_success": "They leave, whistling something pointed.",
            "mild_failure": "They call you a traitor, on a very high note.",
            "failure": "They whistle under your window all night.",
            "critical_failure": "They report your humming out of spite, and you're fined.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
