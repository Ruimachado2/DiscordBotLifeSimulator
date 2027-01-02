# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   toxic_boss [work/toxic_boss.py]: stand_up_for_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows toxic_boss, when "stand_up_for_yourself" went badly.

EVENT = {
    "id": "after_toxic_boss",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "toxic_boss",
        "option": "stand_up_for_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Back Room Resistance",
    "description": "You **stood up to that boss** and it did not go well. Still, people saw you try. One of the people who watched has asked you to a secret meeting behind the garden centre, to plan something.",
    "options": [
        {
            "label": "Lead the resistance",
            "description": "Draw up a plan on a napkin.",
            "critical_success": "Your plan is so brilliant that the whole lot of them get an apology and a payout, you included.",
            "success": "A calm, fair letter, signed by all. It works.",
            "mild_success": "You agree on biscuits and a second meeting.",
            "mild_failure": "Everybody wants you to do the talking.",
            "failure": "The boss is at the next table.",
            "critical_failure": "The napkin blows into the boss's soup. Your name is on it, twice.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Give them honest advice",
            "description": "Tell them what you'd do differently.",
            "critical_success": "Your advice saves them all, and a grateful colleague buys you a splendid supper.",
            "success": "They listen carefully and feel braver.",
            "mild_success": "They take half of it.",
            "mild_failure": "You end up complaining for two hours.",
            "failure": "Somebody takes notes for the wrong side.",
            "critical_failure": "You act out what not to do, and it goes even worse than the first time, in front of everyone.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Stay out of it",
            "description": "You've done your bit.",
            "critical_success": "You go home, sleep wonderfully and feel entirely free of the whole business.",
            "success": "You wish them luck and buy a bedding plant.",
            "mild_success": "You feel a bit of a coward, with a nice plant.",
            "mild_failure": "They call you a legend, then a traitor.",
            "failure": "They put your name down anyway.",
            "critical_failure": "The uprising is blamed on you in your absence, and you're sent the bill for the napkins.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
