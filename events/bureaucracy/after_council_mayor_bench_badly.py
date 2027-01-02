# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_mayor_bench [bureaucracy/council_mayor_bench.py]: raise_the_matter_of_the_drains on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_mayor_bench, when "raise_the_matter_of_the_drains" went badly.

EVENT = {
    "id": "after_council_mayor_bench_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_mayor_bench",
        "option": "raise_the_matter_of_the_drains",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Alone on the Bench",
    "description": "You never did get the drains heard at that bench opening. Today you find Mayor {mayor} on the very same bench, **alone, with a sandwich** and nowhere to hide.",
    "options": [
        {
            "label": "Sit down and explain",
            "description": "Slowly, with diagrams",
            "critical_success": "He listens to every word, and men are digging by Friday. He gives you half the sandwich too.",
            "success": "He writes 'drains' on his napkin and means it.",
            "mild_success": "He agrees to look at one drain.",
            "mild_failure": "He explains his sandwich to you.",
            "failure": "The mayor's gold chain gets caught on your button and that's all anyone talks about.",
            "critical_failure": "You gesture widely and knock his lunch into the very drain.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
            "standing": {
                "critical_success": {"council": "+1"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Just keep him company",
            "description": "No drains, promise",
            "critical_success": "You have the nicest chat. At the end, he brings up drains himself and fixes them.",
            "success": "A kind quarter of an hour. He seems grateful.",
            "mild_success": "You manage nine minutes without saying 'drain'.",
            "mild_failure": "You say 'drain' without thinking and he sighs.",
            "failure": "He falls asleep on your shoulder and you can't move.",
            "critical_failure": "A gull gets the sandwich and he thinks it was you.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Pour a jug into the drain",
            "description": "A live demonstration",
            "critical_success": "The drain backs up right on cue. He's so alarmed that he funds the whole street at once.",
            "success": "It gurgles convincingly. He takes a photo.",
            "mild_success": "It drains perfectly the first time. The second time it doesn't.",
            "mild_failure": "The drain swallows it like a champion.",
            "failure": "You pour it over his shoes.",
            "critical_failure": "A fountain goes up and you're billed for cleaning the mayor's gold chain.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}
