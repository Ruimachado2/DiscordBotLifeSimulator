# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_boss_grudge [cast/boss_grudge.py]: have_it_out_with_them on a big win (in 2 to 7 days)
# --- End of story links ---

# After clearing the air, the boss makes a peace offering.

EVENT = {
    "id": "cast_boss_the_new_mug",
    "title": "A Mug With Your Name On",
    "conditions": {
        "flags": [
            "has_job",
        ],
        "cast": {
            "boss": "met",
        },
    },
    "after": {
        "event": "cast_boss_grudge",
        "option": "have_it_out_with_them",
        "outcome": "big_win",
        "in_days": [
            2,
            7,
        ],
    },
    "once": True,
    "description": "Since you talked about your problems, {boss} has been trying very hard. This morning there's a brand new mug on your desk with your name on it, spelled nearly right.",
    "options": [
        {
            "label": "Use it proudly",
            "description": "Loud sips.",
            "critical_success": "{boss} is so pleased that they find you a rise that had been 'down the back of something'.",
            "success": "It's a good mug. Things at work have never been easier.",
            "mild_success": "It dribbles slightly. You persevere.",
            "mild_failure": "You leave it unwashed and {boss} notices.",
            "failure": "You knock it over the month's figures.",
            "critical_failure": "The handle comes off during a meeting, with most of the tea and your dignity.",
            "checks": {
                "job_performance": 1,
            },
            "effects": {
                "job_performance": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "performance_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
            "critical_success_sets": {
                "income": "+2",
            },
            "sets": {
                "cast": {
                    "boss": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "boss": "-1",
                },
            },
        },
        {
            "label": "Get them one back",
            "description": "Two can do kindness.",
            "critical_success": "You find a mug that says exactly what they are to you, in the nice way. {boss} has to step outside.",
            "success": "They're delighted. The office mug war is officially over.",
            "mild_success": "They like it, though they have rather a lot of mugs.",
            "mild_failure": "You spell their name wrong on it.",
            "failure": "The shop's printing says 'BOSS' with one S.",
            "critical_failure": "It arrives with a rude slogan you did not order.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "stress": 15,
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "boss": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "boss": "-1",
                },
            },
        },
        {
            "label": "Take it home for safekeeping",
            "description": "Nothing that nice survives a work sink.",
            "critical_success": "{boss} is touched that you treasure it, and tells you to treasure an early finish too.",
            "success": "It's safe at home and you're thought of warmly.",
            "mild_success": "{boss} wonders where it went.",
            "mild_failure": "{boss} thinks you've thrown it away.",
            "failure": "It breaks on the bus.",
            "critical_failure": "You're accused of taking office property, by the person who gave it to you.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
            "failure_sets": {
                "cast": {
                    "boss": "-1",
                },
            },
        },
    ],
}
