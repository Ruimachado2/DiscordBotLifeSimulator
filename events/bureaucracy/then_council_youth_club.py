# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_youth_club [bureaucracy/after_council_youth_club.py]: donate_a_biscuit_supply on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_youth_club, when "donate_a_biscuit_supply" went well.

EVENT = {
    "id": "then_council_youth_club",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_youth_club",
        "option": "donate_a_biscuit_supply",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Chief Dunker",
    "description": "Your **biscuit donation** went down well at the youth club. The members have since formed two bitter camps over dunking, and only the person who brought the biscuits can rule.",
    "options": [
        {
            "label": "Test them scientifically",
            "description": "Stopwatch, tea, clipboard.",
            "critical_success": "Your findings are so thorough that both camps shake hands. They name a mug after you.",
            "success": "A clear winner and everyone accepts it.",
            "mild_success": "The results are close and slightly soggy.",
            "mild_failure": "Your stopwatch falls in the tea.",
            "failure": "Every biscuit breaks. Science weeps.",
            "critical_failure": "You scald your fingers and the camps agree it was your fault.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": "-XS"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Declare both sides right",
            "description": "Diplomacy, with crumbs.",
            "critical_success": "Your speech on the many ways to enjoy a biscuit is printed on the club wall. Peace for ever.",
            "success": "They grumble, then share.",
            "mild_success": "A truce until the next packet.",
            "mild_failure": "Both sides feel cheated.",
            "failure": "They ask which side you're really on.",
            "critical_failure": "The camps unite to pelt you with paper hats.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Ban dunking",
            "description": "Someone has to be firm.",
            "critical_success": "The silence is total, then respectful. Not a crumb is lost and the caretaker gives you a voucher.",
            "success": "The floor is cleaner than it's been in years.",
            "mild_success": "They obey, mostly, behind your back.",
            "mild_failure": "They dunk harder.",
            "failure": "A protest march circles the ping-pong table.",
            "critical_failure": "You're caught dunking, on the very same evening.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
