# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_awkward_wave [neighbours/after_neighbour_awkward_wave.py]: join_the_team on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_awkward_wave, when "join_the_team" went well.

EVENT = {
    "id": "then_neighbour_awkward_wave",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_awkward_wave",
        "option": "join_the_team",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Quiz Final",
    "description": "You did your bit on the pub quiz team, and they want to keep you. Next week is **the county final**, against a team in matching jumpers.",
    "options": [
        {
            "label": "Revise properly",
            "description": "Capitals, kings, cheeses",
            "critical_success": "You answer the last, deciding question at once. The prize money is yours to share and the team in jumpers are in tears.",
            "success": "A proud second place and a small prize.",
            "mild_success": "You contribute one excellent fact about otters.",
            "mild_failure": "You revised the wrong century.",
            "failure": "You fall asleep in the music round.",
            "critical_failure": "You confidently insist on a wrong answer, and it loses the whole final.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Get matching jumpers",
            "description": "Team spirit is everything",
            "critical_success": "The team looks magnificent, wins on spirit and you've never belonged so much.",
            "success": "Everyone loves them, and you place well.",
            "mild_success": "The sleeves are a bit long.",
            "mild_failure": "They arrive in bright mustard.",
            "failure": "The other team has nicer ones.",
            "critical_failure": "Yours shrinks on the night and you do the quiz stuck in it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Spy on the jumpers",
            "description": "Know your enemy",
            "critical_success": "You learn they know nothing about geography, your captain chooses questions to match and you win easily.",
            "success": "A useful tip, well used.",
            "mild_success": "You learn their favourite crisps.",
            "mild_failure": "They spot you behind the fruit machine.",
            "failure": "You end up joining their round by mistake.",
            "critical_failure": "You're caught, and both teams are very disappointed in you.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
    ],
}
