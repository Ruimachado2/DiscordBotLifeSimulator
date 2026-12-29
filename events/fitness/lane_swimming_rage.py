# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fitness_relay_team [fitness/crawl_womans_relay.py]: join_the_crawl_woman_and_race on a big win (in 2 to 9 days)
# --- End of story links ---

# The slow lane, the fast lane and a man doing breaststroke with his head up.

EVENT = {
    "id": "fitness_lane_swimming_rage",
    "title": "Lane Etiquette at the Pool",
    "description": (
        "It's the Tuesday evening swim at the leisure centre, and {name} is in the medium lane, "
        "which has become a crowded motorway. Ahead is a man doing breaststroke with his head "
        "very high out of the water, and behind is a woman doing an aggressive front crawl.\n\n"
        "A lifeguard with a whistle is watching, hoping for something to happen."
    ),
    "options": [
        {
            "label": "Overtake the breaststroke man",
            "description": "Pass on the left. Politely.",
            "critical_success": "You glide past in a perfect line, the man nods, and a few swimmers applaud in the water. You finish a personal best.",
            "success": "A clean overtake and a clear stretch of lane. Smooth and satisfying.",
            "mild_success": "You pass him but kick his float. He accepts your apology with great dignity.",
            "mild_failure": "You try to pass and meet the aggressive crawl woman head-on. A tangle of arms.",
            "failure": "You swallow a mouthful of chlorine and have to hang on the wall for a minute.",
            "critical_failure": "You lose your swimming costume on the turn. The lifeguard blows the whistle and the whole pool is told.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Switch to the slow lane",
            "description": "Peace is worth a few places.",
            "critical_success": "The slow lane is a delight: warm, calm and full of friendly retired people who invite you for a coffee.",
            "success": "A lovely, relaxed swim. You do twenty lengths without a single elbow.",
            "mild_success": "It's quiet but you realise you've been swimming slower than a lilo.",
            "mild_failure": "A woman in a floral cap tuts at you, for no reason you can see.",
            "failure": "The slow lane is moving at a glacial pace, and you get cramp from waiting.",
            "critical_failure": "A group of lessons arrives and you're surrounded by seven-year-olds with armbands.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "fitness": "+XS"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Complain to the lifeguard",
            "description": "Rules are rules.",
            "critical_success": "The lifeguard agrees and blows the whistle, and every swimmer in the lane is moved. You get the whole lane to yourself.",
            "success": "The lifeguard has a word with the breaststroke man. It works, mostly.",
            "mild_success": "The lifeguard nods and shrugs. At least you were heard.",
            "mild_failure": "The lifeguard points to a sign about swimming etiquette. It is long.",
            "failure": "The lifeguard asks you to stop shouting in the pool.",
            "critical_failure": "You are told, kindly, to leave the pool for causing a disturbance.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Join the crawl woman and race",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_relay_team",
                                "option": "swim_the_last_leg",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'My fourth leg,' she says, and races you properly. A draw, and you both get out grinning.",
                    "failure": "She says the relay must have been a fluke, and kicks water in your face.",
                },
            ],
            "description": "If you can't beat her.",
            "critical_success": "You match her length for length and finish side by side. She shakes your hand and asks if you want to join her club.",
            "success": "A fierce race and a draw. You both get out of the pool grinning.",
            "mild_success": "You lose by a stroke, but she's impressed you tried.",
            "mild_failure": "You get a leg cramp at length ten. She doesn't stop.",
            "failure": "She turns and kicks water in your face. You're out of breath and out of the race.",
            "critical_failure": "She wins by three lengths, and tells everyone in the changing room.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+L", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Swim underneath the lot of them",
            "description": "There's a whole empty pool down there.",
            "conditions": {"flags": ["mut_gills"]},
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "You surface directly under the breaststroke man and carry him, shouting, the length of the pool.",
            "failure": "The lifeguard can't see you come up, dives in to rescue you and is very cross about it.",
            "mild_failure": "The aggressive crawl woman kicks you in the gills on her way over.",
            "mild_success": "You get your lengths in along the tiles, sharing them with a lost hair bobble.",
            "success": "Twenty peaceful lengths along the bottom. No elbows, no floats, no etiquette at all.",
            "critical_success": "You find your calm down there, plus a pound coin and somebody's lost goggles. A perfect swim.",
        },
    ],
}
