# The Gravy Pipeline

EVENT = {
    "id": "invent_gravy_pipeline",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Gravy Pipeline",
    "description": (
        "Tired of the hot-gravy-in-a-jug dance at every Sunday roast, you have built a "
        "pipeline from the kitchen to the dining table. It has a tap at every seat. "
        "It runs along the ceiling and through two walls.\n\n"
        "You are very proud. The pipework is mostly drainpipe and the pump is a bit loud. "
        "Your dinner guests are arriving in ten minutes."
    ),
    "options": [
        {
            "label": "Switch it on for the guests",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_edible_wallpaper",
                            },
                        ],
                        "not_happened": [
                            {
                                "event": "invent_edible_wallpaper",
                                "option": "take_it_down_and_paint_instead",
                            }
                        ],
                    },
                    "success": "Gravy at every seat, roast-dinner wallpaper behind it. Guests lick the room clean.",
                    "failure": "The pump surges, the gravy meets the gravy wallpaper and the hallway becomes, legally, a dinner.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_gravy_pipeline",
                            },
                        ],
                    },
                    "success": "Pipeline, second attempt. You've fixed the drip. Everyone applauds the ceiling.",
                    "failure": "You swore it was fixed this time. The guests brought umbrellas, and need them.",
                },
            ],
            "description": "Gravy on tap. What could go wrong.",
            "critical_success": "Gravy flows perfectly to every seat. Guests weep with joy and your auntie asks for one for her own table.",
            "success": "A smooth and delicious roast, with only one small drip. Everyone gets exactly the right amount.",
            "mild_success": "Most taps work, one spits, and your uncle is gravy-splashed. He decides it's a compliment.",
            "mild_failure": "The tap at seat three sprays the tablecloth and Gran says it's 'very modern'. You mop up for an hour.",
            "failure": "The pump surges and the ceiling drips for ten minutes. Nobody finishes their dinner.",
            "critical_failure": "The whole pipeline bursts at once. A brown wave carries you down the hall, out of the front door and into legend. Next door's dog is inconsolable for nearly four seconds.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"money": "-S"},
            "deadly": "Swept away in a gravy flood",
        },
        {
            "label": "Test it on a quiet Tuesday",
            "description": "With water. Because you are sensible.",
            "critical_success": "The test goes flawlessly and you fix three tiny leaks. The Sunday roast later is the best of your life.",
            "success": "You find two leaks and a loose tap. Sunday will be smooth, and you feel clever.",
            "mild_success": "You find one leak and mop it up. Good enough, although the pump does hum a lot.",
            "mild_failure": "The water test floods the hallway. You decide not to tell anyone.",
            "failure": "The test floods the neighbour's ceiling, as the pipe somehow went through their wall.",
            "critical_failure": "A joint gives way and the ceiling collapses onto the sofa. Both need replacing, and you're the one paying.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"money": "-M"},
            "standing": {"failure": {"neighbours": "-1"}},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Patent it",
            "description": "Gravy pipelines are the future.",
            "critical_success": "A big food company licenses the pipeline for restaurants. Your pocket is gravy-coloured with gold.",
            "success": "The patent office is curious and a food magazine writes a nice piece. You make a bit from licensing.",
            "mild_success": "The patent is approved, though the examiner has a lot of questions about the ceiling.",
            "mild_failure": "The patent is refused because it is 'too much like a pipe'. You pay the fee all the same.",
            "failure": "A rival claims they invented it first, and has a drawing from 1974. You settle for a small fee.",
            "critical_failure": "The patent clerk eats a Sunday roast while reading your application, and decides gravy is not a serious matter. You owe a legal bill.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "intelligence": "+XS"},
            "failure_effects": {"money": "-S"},
            "money_lost": {"critical_failure": -110},
        },
        {
            "label": "Take it down and use a jug",
            "description": "A jug is perfectly fine.",
            "critical_success": "The jug is a revelation. You enjoy the simplest roast in years and a lovely snooze afterwards.",
            "success": "The roast goes smoothly. The pipeline is stored in the shed beside your other good ideas.",
            "mild_success": "The jug does its job, though Dad says 'it's not the same'. He has seconds.",
            "mild_failure": "You take the pipeline down, but one piece stays up, and drips on the pudding.",
            "failure": "Without the pipeline, you somehow spill gravy in four places. The jug has never been so messy.",
            "critical_failure": "You trip with the jug and gravy hits a neighbour's cat, who was only looking in. The cat is not forgiving for weeks.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
