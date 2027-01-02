# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_lawn_contest [neighbours/lawn_contest.py]: recruit_the_snails on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_lawn_contest, when "recruit_the_snails" went badly.

EVENT = {
    "id": "after_neighbour_lawn_contest_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_lawn_contest",
        "option": "recruit_the_snails",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Judgement Day Lawn",
    "description": "Your plan to **get the snails to work for you** only meant they stayed in your life. Saturday has arrived, the judge is at your gate and there are still snails in your garden.",
    "options": [
        {
            "label": "Call it a wildlife home",
            "key": "enter_it_as_a_sanctuary",
            "description": "A wildlife lawn",
            "critical_success": "The judge loves your home for wildlife so much that he invents a prize for it, with money. Norris turns a strange colour.",
            "success": "You win 'Best for Nature' and a rosette.",
            "mild_success": "You get a mention for honesty.",
            "mild_failure": "The judge treads on something and marks you down.",
            "failure": "A snail climbs the judge's leg.",
            "critical_failure": "The snails eat the scorecard and the judge leaves in tears.",
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Carry them all to safety",
            "description": "Clear the lawn by hand",
            "critical_success": "You move every last one to a nice patch of weeds and the lawn shines. You beat Norris easily.",
            "success": "A frantic hour, a clean lawn and a respectable second place.",
            "mild_success": "You miss a few. They wave from the roses.",
            "mild_failure": "They're quicker than you'd think.",
            "failure": "You put your back out bending.",
            "critical_failure": "You slip on one, cartwheel into the judge and land on your wrist. He lands on the snails.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Report Norris",
            "description": "The bucket speaks for itself",
            "critical_success": "The judge finds snail trails leading straight to his shed. He is disqualified and you take the cup.",
            "success": "Norris gets a stern word and you get a fair hearing.",
            "mild_success": "The judge believes you but can't prove it.",
            "mild_failure": "Norris weeps about his eleven years and everyone sides with him.",
            "failure": "The snails refuse to back up your story.",
            "critical_failure": "The judge finds a spare snail backpack in your pocket and makes up his own mind.",
            "effects": {"social": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
    ],
}
