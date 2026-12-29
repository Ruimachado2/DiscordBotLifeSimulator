# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_flask_man [the_park/flask_man.py]: offer_to_share on a win (in 5 to 12 days)
# --- End of story links ---

# The Contested Bench

EVENT = {
    "id": "park_contested_bench",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Contested Bench",
    "description": "There is one bench in the sun, and you and a man with a tartan flask have reached it at exactly the same moment. Neither of you has sat down yet. There are no friends at a time like this.",
    "options": [
        {
            "label": "Sit down first",
            "description": "Possession is everything.",
            "critical_success": "You land with such authority that he salutes, hands you the spare cup from his flask and retires to the shade for the afternoon. The bench is yours.",
            "success": "You get the sunny end. He gets the end with the splinter.",
            "mild_success": "You sit down together, hip to hip, and neither of you gives an inch. It's warm, at least.",
            "mild_failure": "You sit on his sandwiches. You keep the bench, but at what price?",
            "failure": "He was already sitting by the time you bent your knees. You perch on a bin.",
            "critical_failure": "You miss the bench entirely and sit in the only wet patch for a mile.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Offer to share",
            "conduct": "kind",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_flask_man",
                                "option": "sit_and_have_a_cup",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'Our bench,' he says, and has poured you a cup before you've sat down.",
                    "failure": "He says one cup of tea didn't make it yours, and stares until you leave.",
                },
            ],
            "description": "It's a long bench. In theory.",
            "critical_success": "He turns out to be excellent company and a retired champion at crosswords. You leave with a new hobby and half a pork pie.",
            "success": "You share the bench and a pleasant silence.",
            "mild_success": "You share the bench, but he narrates every passing pigeon.",
            "mild_failure": "He accepts, then spreads out a newspaper the size of a tablecloth over your half.",
            "failure": "He says he has 'arrangements' with this bench and stares until you leave.",
            "critical_failure": "He complains to the park keeper, who draws a chalk line down the middle and puts you on the wrong side.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Take the grass",
            "description": "Be the bigger person, lower down.",
            "critical_success": "The grass is perfect, the sun follows you, and the man with the flask looks on with open envy.",
            "success": "You have a lovely lie down on the grass. Benches are overrated.",
            "mild_success": "The grass is nice, if a bit lumpy.",
            "mild_failure": "You lie in something. You choose not to find out what.",
            "failure": "A sprinkler comes on directly underneath you.",
            "critical_failure": "You doze off and wake at dusk, locked in the park, with a goose standing on your chest.",
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+XS"},
        },
    ],
}
