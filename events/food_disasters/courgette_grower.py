# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_courgette_glut [food_disasters/courgette_glut.py]: cook_your_way_through_them, set_up_a_stall_at_the_gate on a win (in 5 to 14 days)
# --- End of story links ---

# After the courgettes: the grower finally comes to the door.

EVENT = {
    "id": "food_courgette_grower",
    "title": "The Courgette Grower Reveals Themselves",
    "description": "A small, muddy person in a sun hat is at your gate with a wheelbarrow. It's the courgette grower. They have heard what you did with the last lot, and they've been so encouraged that they've brought the rest. One of them has its own blanket.",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "food_courgette_glut",
            "option": "cook_your_way_through_them",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "food_courgette_glut",
            "option": "set_up_a_stall_at_the_gate",
            "outcome": "win",
            "in_days": [5, 14],
        },
    ],
    "options": [
        {
            "label": "Take the whole barrow",
            "description": "You're in this now.",
            "critical_success": "You turn the lot into chutney that the street fights over. The grower cries into their hat and you split the takings.",
            "success": "You take them all, and a standing invitation to the allotment.",
            "mild_success": "You take most. The one with the blanket stays with its owner.",
            "mild_failure": "You have nowhere to put them. The bath is now courgettes.",
            "failure": "They go soft faster than you can cook. The smell is green.",
            "critical_failure": "The shelf in the hall gives way under the big one and takes the meter cupboard with it.",
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask for gardening lessons instead",
            "description": "Learn at the source.",
            "critical_success": "You have the gift. By August you are the one leaving vegetables on doorsteps, unseen and terrible.",
            "success": "A happy afternoon in the soil. You come home with seedlings and a tan.",
            "mild_success": "You learn which end of a courgette goes up.",
            "mild_failure": "They talk about slugs for two hours.",
            "failure": "You pull up their prize plant, thinking it was a weed.",
            "critical_failure": "You step backwards into the water butt.",
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Say you've gone off courgettes",
            "description": "Gently but firmly.",
            "critical_success": "They understand completely, and come back the next week with strawberries. Excellent strawberries.",
            "success": "They nod, a bit sadly, and wheel them on to number twelve.",
            "mild_success": "They leave just the one, for emergencies.",
            "mild_failure": "Their lip goes. You take two.",
            "failure": "They say nothing and leave the barrow.",
            "critical_failure": "They tell the whole street you're a vegetable snob.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Talk marrows with them",
            "description": "As one large-vegetable person to another.",
            "critical_success": "You describe, just as an idea, how someone might move a marrow past a sleeping guard. They are fascinated and put you in charge of their prize vegetables.",
            "success": "You swap marrow talk until dark. They have never had such a good listener.",
            "mild_success": "You almost say 'golden' and turn it into a cough.",
            "mild_failure": "They ask how you know so much about marrow security.",
            "failure": "They recognise your face from an old newspaper and wheel the barrow home, fast.",
            "critical_failure": "You mime the getaway and knock the barrow down the hill.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"flags": ["heist_pulled_off"]},
            "checks": {"social": 1},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "allot_weigh_in", "outcome": "big_win"}]},
                    "success": "They were in the tent on show day. They ask you to tell it again, from the wheelbarrow onwards, until dark.",
                    "failure": "They were in the tent on show day, and their marrow lost. They wheel the barrow home, fast.",
                }
            ],
        },
    ],
}
