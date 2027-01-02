# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_coconut_shy [funfair/coconut_shy.py]: throw_as_hard_as_you_can on high success (in 1 to 4 days)
# --- End of story links ---

# The Coconut at Home

EVENT = {
    "id": "fair_coconut_at_home",
    "title": "The Coconut at Home",
    "description": "The coconut you knocked down at the fair has been on the kitchen table ever since. It's very heavy, and you can't hear any milk moving inside.",
    "after": {
        "event": "fair_coconut_shy",
        "option": "throw_as_hard_as_you_can",
        "outcome": "success",
        "in_days": [
            1,
            4,
        ],
    },
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Crack it open",
            "description": "Hammer. Doorstep.",
            "critical_success": "Inside is a tight roll of old notes and a slip reading WELL THROWN.",
            "success": "A perfectly good coconut. You eat it with enormous pride.",
            "mild_success": "It splits unevenly and you eat the bigger half off the floor.",
            "mild_failure": "It rolls off the step and you chase it down the path.",
            "failure": "You miss and catch your thumb.",
            "critical_failure": "It doesn't crack. The step does, and needs seeing to.",
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+S",
                "health": "+XS",
            },
            "failure_effects": {
                "health": -15,
            },
        },
        {
            "label": "Return it to the stall",
            "conduct": "honest",
            "description": "It may be needed.",
            "critical_success": "The stallholder is so touched he can hardly speak. Nobody has ever brought one back. He lets you choose anything from the prize shelf and gives you a few coins.",
            "success": "He glues it straight back on its post and shakes your hand warmly.",
            "mild_success": "He takes it, with deep suspicion.",
            "mild_failure": "He says it isn't one of his, though it has his moss on it.",
            "failure": "He thinks you're after your money back and shouts about it.",
            "critical_failure": "The fair has moved on. You carry a coconut round town all day.",
            "money_gained": {
                "critical_success": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Keep it as a trophy",
            "description": "You won it fair and square.",
            "critical_success": "Visitors ask to hold it. You tell the story so well that it grows a little every time.",
            "success": "It looks magnificent on the shelf.",
            "mild_success": "It looks fine on the shelf, from one side.",
            "mild_failure": "It keeps rolling off the shelf.",
            "failure": "Nobody believes you won it. Nobody has ever won one.",
            "critical_failure": "It starts to grow moss, and you begin to feel like a stallholder.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
        },
        {
            "label": "Use the melon trick",
            "description": "Elbows out. Think of the coconut.",
            "conditions": {
                "happened": [
                    {"event": "cast_lifter_melon_show", "option": "do_the_trick", "outcome": "win"}
                ]
            },
            "critical_success": "It bursts in two perfect halves and a shower of old coins. You bow to the kitchen.",
            "success": "One squeeze and it's open. You eat it feeling unstoppable.",
            "mild_success": "It cracks, eventually, after a lot of grunting.",
            "mild_failure": "It shoots out from between your elbows and under the cooker.",
            "failure": "A melon gives. A coconut doesn't. Your elbows will remember this.",
            "critical_failure": "It flies out of your arms and through a pane of glass.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
