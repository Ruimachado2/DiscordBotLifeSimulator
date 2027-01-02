# The Industrial Trampoline

EVENT = {
    "id": "neighbour_trampoline",
    "stages": ["teen", "young_adult"],
    "title": "The Industrial Trampoline",
    "description": (
        "The family next door has bought a trampoline. It's the size of a "
        "tennis court, has a warning label in nine languages and was "
        "delivered by crane.\n\n"
        "Their kids say you can have a go. One of them says, quite calmly, "
        "that you can see the next town from the top bounce."
    ),
    "options": [
        {
            "label": "Go for the top bounce",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_rocket_boots",
                                "option": "light_them_both_at_once",
                            },
                        ],
                    },
                    "mild_success": "It's higher than the boots ever got you. You can see three ponds.",
                    "success": "You've flown with fireworks on your shoes. This is gentle. You wave at the man on the plane.",
                    "failure": "You bounce over three gardens into a greenhouse. The rocket boots should have taught you something.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_bouncy_castle",
                                "option": "have_a_go_anyway",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The bouncy castle at the fête was just practice. You bounce so high you wave to a man on a plane, and he waves back.",
                },
            ],
            "description": "Aim for the clouds.",
            "critical_success": "You touch a cloud. It's damp. You land perfectly to a standing ovation from the whole street.",
            "success": "You bounce so high you wave to a man on a plane. He waves back. Absolutely magical.",
            "mild_success": "You get very high and see the next town. It's not as nice as you hoped, but the view is great.",
            "mild_failure": "You bounce off the edge into their pond. The pet fish are not happy.",
            "failure": "You bounce over three gardens and land in a greenhouse.",
            "critical_failure": "You bounce so high you land on the church spire. The spire wins.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "fitness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Bounced on to the church spire from a neighbour's trampoline",
        },
        {
            "label": "Teach the kids tricks",
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "A forward roll, then juggling in mid-air. You are not just a hero but a legend with the under-tens.",
                    "failure": "You try juggling in mid-air and end up stuck in the springs under a shower of little oranges. The kids film it for ages.",
                }
            ],
            "description": "You did gym classes. Once. For a week.",
            "critical_success": "The kids pick up backflips in an hour and the parents ask you to coach their trampoline team. Paid!",
            "success": "You teach the kids a forward roll and become their hero. They tell everyone about you.",
            "mild_success": "You teach them a trick you made up. They love it. It doesn't have a name yet.",
            "mild_failure": "The kids teach you tricks instead. They're much better. You feel very small.",
            "failure": "You do a seat drop and get stuck in the springs. The kids film it for ages before helping.",
            "critical_failure": "You fail a somersault and land on your own face. The video travels further than you did.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Sit on it and have a picnic",
            "description": "A very bouncy blanket.",
            "critical_success": "The gentlest picnic of your life. You eat sandwiches in the sun and the trampoline rocks you to sleep.",
            "success": "A lovely, wobbly picnic. The family joins in and brings a quiche.",
            "mild_success": "Every time anyone moves, the crisps go everywhere. Still nice.",
            "mild_failure": "A child jumps on at full speed. Your sandwiches are now on the roof.",
            "failure": "The juice carton bounces and soaks everyone. The family looks at you like it's your fault.",
            "critical_failure": "The trampoline launches the whole picnic over the fence, including the dog. The dog is fine. The neighbours are not.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-M"},
        },
        {
            "label": "Complain to the council",
            "description": "It blocks your sun. And your sanity.",
            "critical_success": "The council says it is 'very important to the nation' and sells tickets to see it. You get a share for finding it.",
            "success": "The council makes them lower it a bit. Your garden gets the sun back and the kids still wave at you.",
            "mild_success": "The council sends a man who bounces on it for an hour and says 'it's fine'. He seemed happy.",
            "mild_failure": "The council says you need to fill in permission forms. There are forty pages of them.",
            "failure": "The kids find out you complained. They bounce up and stare into your window every morning.",
            "critical_failure": "The council agrees with you and confiscates the trampoline. The whole street blames you, for ever.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
