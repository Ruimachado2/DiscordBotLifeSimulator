# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_lookalike_judge [celebrity_encounters/lookalike_judge.py]: declare_a_fourteen_way_tie on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_lookalike_judge, when "declare_a_fourteen_way_tie" went well.

EVENT = {
    "id": "after_celeb_lookalike_judge_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_lookalike_judge",
        "option": "declare_a_fourteen_way_tie",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Impartial Judge",
    "description": "Your fourteen-way tie made you famous as **the fairest judge in town**. The fête committee wants you to judge the sponge cakes, where feelings run much higher.",
    "options": [
        {
            "label": "Declare another tie",
            "description": "It worked before",
            "critical_success": "Nine cakes share first place and the bakers hug. You're sent home with nine slices and your fee.",
            "success": "Everyone wins. Everyone's content.",
            "mild_success": "Most are content. One baker wanted to win properly.",
            "mild_failure": "A baker asks what the point of you is.",
            "failure": "They want their money for entering back.",
            "critical_failure": "Nine bakers turn on you with nine piping bags.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Pick one honestly",
            "description": "Somebody has to win",
            "critical_success": "Your choice and your reasons are so fair that even the loser shakes your hand.",
            "success": "A clear winner and only a little complaining.",
            "mild_success": "You pick well but explain badly.",
            "mild_failure": "You pick the shop-bought one.",
            "failure": "Second place's family won't look at you.",
            "critical_failure": "You bite a sugar decoration and crack a tooth filling.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Taste until sure",
            "description": "Thoroughness above all",
            "critical_success": "Forty forkfuls later you're certain, happy and applauded.",
            "success": "Very thorough. Very full.",
            "mild_success": "You're sure, and slightly green.",
            "mild_failure": "You've eaten the winner entirely.",
            "failure": "You have to lie down in the tea tent.",
            "critical_failure": "You burp on the winning cake during the presentation.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"health": 1},
        },
    ],
}
