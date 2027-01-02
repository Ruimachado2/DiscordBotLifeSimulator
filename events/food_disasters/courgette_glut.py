# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_courgette_grower [food_disasters/courgette_grower.py]: cook_your_way_through_them, set_up_a_stall_at_the_gate on a win (in 5 to 14 days)
# --- End of story links ---

# The Courgette Glut

EVENT = {
    "id": "food_courgette_glut",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Courgette Glut",
    "description": (
        "Someone on the road has grown too many courgettes and has been leaving them on doorsteps in the night. "
        "You have eleven. One is the size of a cricket bat.\n\n"
        "There is no note. Just a faint sense of being watched by a very generous person."
    ),
    "options": [
        {
            "label": "Cook your way through them",
            "description": "Courgette cake, courgette fritters, courgette sorrow.",
            "critical_success": "Your courgette brownies are so good that the whole road asks for the recipe. Nobody can tell, which is the best bit.",
            "success": "You work through the lot: soup, fritters and a loaf that is mostly green. You feel virtuous and slightly smug.",
            "mild_success": "You get through seven. The loaf is dense, but edible, and you freeze the rest in a spirit of hope.",
            "mild_failure": "The fritters are soggy and the kitchen smells of wet lawn. You eat them anyway out of respect for the courgette.",
            "failure": "Your courgette cake collapses in the middle. It tastes of sweet grass and you eat a third of it out of pride.",
            "critical_failure": "The cricket bat one goes in the oven and comes out as hard as a brick. You hurt your pride and break a bit off your actual tooth.",
            "checks": {"intelligence": 1, "health": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"health": "+S", "happiness": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "allot_first_harvest", "option": "eat_every_last_one"}
                        ]
                    },
                    "success": "You have done this once before. Soup, fritters and green loaf go by like old friends.",
                    "failure": "Not again. The first courgette cake collapses and so does something inside you.",
                }
            ],
        },
        {
            "label": "Leave them on someone else's step",
            "conduct": "selfish",
            "description": "Pass it on. That is how it works.",
            "critical_success": "You pass the whole lot on in the dark and nobody spots you. By morning the courgettes have moved three streets away and you feel like a legend.",
            "success": "You spread the courgettes across four doorsteps and get away clean. Three doors down someone leaves you a jar of chutney by way of thanks.",
            "mild_success": "You leave a few on a step and slink off. Someone waves at you the next day, which could mean anything.",
            "mild_failure": "A doorbell camera catches you in your dressing gown. The footage goes up on the street group with the caption 'Courgette Bandit'.",
            "failure": "The person you gave them to turns out to be the grower. They are quietly hurt and you are quietly mortified.",
            "critical_failure": "You are spotted mid-doorstep by the actual grower, who weeps and gives you twelve more. They think you have the gift.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_first_harvest",
                                "option": "leave_them_on_doorsteps",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've left vegetables on doorsteps at dawn before, so you get rid of the lot unseen. A jar of chutney turns up later.",
                }
            ],
        },
        {
            "label": "Set up a stall at the gate",
            "description": "Fifty pence each. Honesty box.",
            "critical_success": "The cricket bat courgette sells for ten pounds to a man who says it is for a village show. The rest go by lunchtime.",
            "success": "The honesty box fills up nicely and nobody steals the tin. A faint pride in the neighbourhood settles over you.",
            "mild_success": "You sell about half and the box holds a few pounds, a button and a very small note that says 'sorry'.",
            "mild_failure": "Someone takes four courgettes and leaves a bus ticket. You consider this to be a form of currency.",
            "failure": "It rains all day. The courgettes get wet, the box gets wet, and you lose the tin to a passing dog.",
            "critical_failure": "Someone leaves a ten-pound note for a single courgette, and then someone steals the whole stall including the box and the table.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
        {
            "label": "Hide them and say nothing",
            "conduct": "shifty",
            "description": "Bury the evidence in the bin.",
            "critical_success": "You bury them under the compost heap with a feeling of mild relief and wake up to a perfect, peaceful morning.",
            "success": "The courgettes go into the compost and the matter is closed. You feel strangely lighter.",
            "mild_success": "You bin eight and keep three. A small, sensible compromise with a vegetable.",
            "mild_failure": "The bin lid will not close. A courgette pokes out of it like a green periscope all week.",
            "failure": "The foxes find them first. You wake to a lawn dotted with half-chewed courgettes and one fox looking quite pleased.",
            "critical_failure": "Bin day is cancelled for a week. By the end you have a very ripe bin and a sudden, unwelcome interest in what courgettes become.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
        },
    ],
}
