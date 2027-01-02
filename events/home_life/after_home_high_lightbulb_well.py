# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_high_lightbulb [home_life/high_lightbulb.py]: borrow_a_ladder_from_a_neighbour on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_high_lightbulb, when "borrow_a_ladder_from_a_neighbour" went well.

EVENT = {
    "id": "after_home_high_lightbulb_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_high_lightbulb",
        "option": "borrow_a_ladder_from_a_neighbour",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Ladder Circuit",
    "description": "Word has spread that you **borrowed a ladder** and survived. Now two other neighbours are on your step, each with a dead bulb and a hopeful face.",
    "options": [
        {
            "label": "Help them all",
            "key": "do_the_rounds",
            "description": "Become the street's bulb person",
            "critical_success": "You change nine bulbs and are paid in cash, cake and open admiration. The street has never been so bright.",
            "success": "Both bulbs are fitted and you're sent home with a little something for your pocket.",
            "mild_success": "You fit one and promise to come back for the other. They give you a biscuit anyway.",
            "mild_failure": "One bulb is the wrong sort, so you walk to the shop twice, at your own expense.",
            "failure": "You blow a fuse and leave a whole kitchen in the dark at teatime.",
            "critical_failure": "You wobble, grab a lampshade and come off the ladder with the whole fitting. It's a short fall and a final one. The lampshade is fine.",
            "deadly": "Came down the ladder with somebody else's light fitting",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Teach them ladder craft",
            "description": "Hold the bottom and explain",
            "critical_success": "Your lesson is so clear that they start a ladder club and make you honorary president.",
            "success": "They both manage it, with you holding the ladder and nodding wisely.",
            "mild_success": "One learns. The other just watches you do it, very attentively.",
            "mild_failure": "You explain for so long that it gets dark. Now they really do need a light.",
            "failure": "You say 'up' when you mean 'stop'. There is a lot of shouting.",
            "critical_failure": "The ladder folds with someone on the second step. They're fine, and telling everyone.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Say you've retired",
            "description": "No more light bulbs for you",
            "critical_success": "They're so impressed by your firm manner that they sort it themselves and bring you a pie to say sorry for asking.",
            "success": "They understand. You spend a peaceful evening under your own working light.",
            "mild_success": "They leave, though one looks back at your glowing hallway for quite a while.",
            "mild_failure": "They wait politely on the step until you feel bad enough to lend them your torch for good.",
            "failure": "They call you 'the hoarder of light'. The name sticks for a bit.",
            "critical_failure": "One tries it alone on a chair, and you end up sweeping up glass and blame.",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
