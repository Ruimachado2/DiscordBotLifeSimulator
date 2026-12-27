# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_rule_forty_one [camping/rule_forty_one.py]: appeal on a win (in 3 days)
# --- End of story links ---

# The Rules Review

EVENT = {
    "id": "camp_rules_review",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "camp_rule_forty_one",
        "option": "appeal",
        "outcome": "win",
        "in_days": 3,
    },
    "title": "The Rules Review",
    "description": "Buttercup Meadows has posted you an invitation. The warden is reviewing rule forty-one, as promised, in the toilet-block foyer, and you're to speak.",
    "options": [
        {
            "label": "Argue for laughter",
            "description": "Bring charts.",
            "critical_success": "Rule forty-one is struck out to thunderous, permitted laughter. They name a pitch after you.",
            "success": "Laughter is now legal until half past ten. You did that.",
            "mild_success": "Chuckling is allowed after nine. Guffawing remains under review.",
            "mild_failure": "The rule stays, but the font is made friendlier.",
            "failure": "They add rule forty-two: no reviewing rule forty-one.",
            "critical_failure": "Your chart is very funny. Everyone laughs, and everyone is banned, chiefly you.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "critical_success_sets": {
                "rep": {
                    "neighbours": "+2",
                },
            },
        },
        {
            "label": "Become assistant warden",
            "description": "Change the system from inside a tabard.",
            "critical_success": "You're given a tabard, a torch and a small allowance. Power suits you.",
            "success": "He appoints you on the spot and slips you a little something for your trouble.",
            "mild_success": "You get the torch but not the tabard. It's a start.",
            "mild_failure": "You're put in charge of counting pegs.",
            "failure": "You fail the lanyard interview.",
            "critical_failure": "You confiscate the warden's own biscuits on day one. He makes you replace the whole tin.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "effects": {
                "intelligence": "+XS",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Say nothing and eat the biscuits",
            "description": "There are biscuits.",
            "critical_success": "You eat so graciously that the warden mistakes you for someone from head office and refunds your pitch.",
            "success": "Excellent biscuits. The meeting goes on around you like a nice radio.",
            "mild_success": "The good biscuits have gone, but the plain ones are fine.",
            "mild_failure": "You crunch during the minute's silence for the old rule book.",
            "failure": "You're asked to take the minutes. It lasts five hours.",
            "critical_failure": "A custard cream goes down the wrong way and you cough until the meeting is abandoned.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
