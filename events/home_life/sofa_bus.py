# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_pavement_sofa [home_life/pavement_sofa.py]: run_it_as_a_lounge, join_the_queue_for_a_sit on a win (in 2 to 8 days)
# May book:
#   home_sofa_terminus [home_life/home_sofa_terminus.py]: help_her_get_it_on_the_bus on a win (in 3 to 9 days)
# --- End of story links ---

# Follows the pavement sofa finding its public.

EVENT = {
    "id": "home_sofa_bus",
    "stages": ["young_adult", "adult", "senior"],
    "after": [
        {
            "event": "home_pavement_sofa",
            "option": "run_it_as_a_lounge",
            "outcome": "win",
            "in_days": [2, 8],
        },
        {
            "event": "home_pavement_sofa",
            "option": "join_the_queue_for_a_sit",
            "outcome": "win",
            "in_days": [2, 8],
        },
    ],
    "once": True,
    "title": "The Bus Arrives",
    "description": "The woman on the pavement sofa has been waiting there for her bus all this time. It has just pulled up. She has one foot on the step and is looking at the sofa.",
    "options": [
        {
            "label": "Help her get it on the bus",
            "conduct": "kind",
            "description": "It's clearly hers now.",
            "critical_success": "The driver is so impressed that he pays you to be rid of it from his route map.",
            "success": "It goes on sideways and everyone cheers.",
            "mild_success": "Most of it goes on.",
            "mild_failure": "The driver won't take a cushion without a ticket.",
            "failure": "It jams in the doors.",
            "critical_failure": "The bus leaves with you on the sofa.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Wave her off",
            "description": "Keep the sofa.",
            "critical_success": "She presses her unused return ticket and a note into your hand. The note is money.",
            "success": "A lovely goodbye. She says it was the best wait of her life.",
            "mild_success": "She gets on without looking back.",
            "mild_failure": "She takes the lamp.",
            "failure": "The bus was the wrong one and she sits down again, cross with you.",
            "critical_failure": "The whole queue gets on the bus to follow her, and blames you for the crush.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Take her seat",
            "description": "At last.",
            "critical_success": "It's still warm, and there's a winning scratch card down the side.",
            "success": "The finest sit on the street, and it's all yours.",
            "mild_success": "A spring has found you.",
            "mild_failure": "It rains at once.",
            "failure": "A new woman arrives and says she's only here till her bus.",
            "critical_failure": "You doze off and wake up being queued for.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
