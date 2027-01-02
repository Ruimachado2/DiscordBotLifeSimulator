# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_quiz_host_checkout [celebrity_encounters/after_celeb_quiz_host_checkout.py]: hide_it_in_a_neighbour_s_hedge on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_quiz_host_checkout, when "hide_it_in_a_neighbour_s_hedge" went badly.

EVENT = {
    "id": "then_celeb_quiz_host_checkout",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_quiz_host_checkout",
        "option": "hide_it_in_a_neighbour_s_hedge",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Street Versus Rex",
    "description": "Someone found out that you **hid the buzzer in a neighbour's hedge**. The neighbours say only one thing will make it right: a street quiz, your team against Rex Brannigan.",
    "options": [
        {
            "label": "Captain the street",
            "description": "Make up for it in public.",
            "critical_success": "You answer the final question and Rex goes pale. The street carries you home with the prize money.",
            "success": "A narrow win. You're forgiven.",
            "mild_success": "A tie, and everyone gets a sausage roll.",
            "mild_failure": "You press the buzzer too early, again and again.",
            "failure": "The street loses and looks at you.",
            "critical_failure": "You shout a wrong answer so loud that the hall window cracks.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Do the refreshments",
            "description": "Say sorry with pastry.",
            "critical_success": "Your pies are so fine that nobody remembers the hedge. Even Rex asks for the recipe.",
            "success": "Full plates and soft hearts.",
            "mild_success": "The pies are decent.",
            "mild_failure": "You run out at half time.",
            "failure": "The pastry is as hard as stone.",
            "critical_failure": "The tray lands in Rex's lap and he wants the suit cleaned.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Slip Rex the wrong answers",
            "description": "Fight dirty.",
            "critical_success": "He reads them out with total confidence and loses badly. Nobody ever finds out.",
            "success": "It works, and your neighbours cheer.",
            "mild_success": "It half works.",
            "mild_failure": "He spots the handwriting.",
            "failure": "He reads out your note.",
            "critical_failure": "You mix up the sheets of paper and give him the right answers.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
    ],
}
