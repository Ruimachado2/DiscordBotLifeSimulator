# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_mayor_bench [bureaucracy/council_mayor_bench.py]: raise_the_matter_of_the_drains on a win (in 2 to 8 days)
# May book:
#   then_council_mayor_bench [bureaucracy/then_council_mayor_bench.py]: hand_the_job_on on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_mayor_bench, when "raise_the_matter_of_the_drains" went well.

EVENT = {
    "id": "after_council_mayor_bench",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_mayor_bench",
        "option": "raise_the_matter_of_the_drains",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Drains Delegate",
    "description": "Ever since you **raised the drains with Mayor {mayor}** and got a proper hearing, you've been the street's drain person. A deputation of neighbours is here about the next thing: the lights in the alley.",
    "options": [
        {
            "label": "Take it to the mayor",
            "description": "You two have an understanding",
            "critical_success": "Mayor {mayor} greets you by name and has the lights up in two days. The street carries you home.",
            "success": "The mayor listens and the lights are ordered.",
            "mild_success": "One light is ordered. It's a good one.",
            "mild_failure": "The mayor thinks you still mean drains.",
            "failure": "You wait all day and see only the back of the chain of office.",
            "critical_failure": "You barge into a private lunch and set the whole alley back a year.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1", "council": "-1"},
            },
        },
        {
            "label": "Rig up fairy lights",
            "description": "Why wait",
            "critical_success": "The alley looks like a film set. People walk it twice just for fun.",
            "success": "It's bright, pretty and nobody trips.",
            "mild_success": "Half of them work, which is half more than before.",
            "mild_failure": "They tangle and you spend the evening inside the knot.",
            "failure": "They fuse the whole end of the street.",
            "critical_failure": "The council removes them and charges you for the trouble.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Hand the job on",
            "description": "Let someone else be the voice",
            "critical_success": "Your chosen successor is brilliant and thanks you with a hamper.",
            "success": "A neighbour takes it on happily and you're free.",
            "mild_success": "They take it on, grumbling.",
            "mild_failure": "Nobody steps up and they all look at you.",
            "failure": "Your successor asks you about everything, hourly.",
            "critical_failure": "They declare you chair of the Alley Committee by a show of hands.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}
