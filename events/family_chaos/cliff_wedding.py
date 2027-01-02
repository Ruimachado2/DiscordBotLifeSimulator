# The Clifftop Wedding

EVENT = {
    "id": "family_cliff_wedding",
    "once": True,
    "stages": ["young_adult", "adult"],
    "title": "The Clifftop Wedding",
    "description": (
        "Your cousin Tamsin is getting married on the edge of a cliff "
        "because it's 'romantic'. The wind is blowing at sixty miles an "
        "hour. The vicar is tied to a post.\n\n"
        "The bouquet is about to be thrown. Every single relative is "
        "eyeing it, and the edge, nervously."
    ),
    "options": [
        {
            "label": "Dive for the bouquet",
            "description": "It's yours. Destiny says so.",
            "critical_success": "You leap, catch the bouquet in one hand and land in a perfect roll. A seagull bows. The family talks of nothing else for years.",
            "success": "You snatch the bouquet out of the air. Everyone cheers and three aunts start planning your wedding.",
            "mild_success": "You catch half the bouquet. The other half goes out to sea. Half a wedding, maybe.",
            "mild_failure": "Aunt Bev gets there first and elbows you into a prickly bush.",
            "failure": "The wind takes the bouquet. You follow it further than you meant to, and land on a ledge.",
            "critical_failure": "The wind carries the bouquet over the edge and you follow it, catching it beautifully on the way down.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Caught the bride's flowers at a wedding on a cliff, on the way down",
            "text_variants": [
                {
                    "conditions": {"partner": "married"},
                    "success": "You snatch the bouquet out of the air. Everyone cheers and three aunts start planning your next wedding, in front of {partner}.",
                    "mild_success": "You catch half the bouquet. The other half goes out to sea. {partner} says one wedding was plenty.",
                }
            ],
        },
        {
            "label": "Hold on to the vicar",
            "description": "Someone has to.",
            "critical_success": "You keep the vicar on the ground through the whole storm. Tamsin names her first child after you, and the vicar gives you a blessing on the house.",
            "success": "The vicar stays put and finishes the vows. Everyone thanks you. You're windswept but heroic.",
            "mild_success": "The vicar loses his hat, but nothing else. The vows are a bit shouted.",
            "mild_failure": "The vicar's robes act like a sail. You both drift to the car park.",
            "failure": "You hold on so hard the vicar's trousers come off. It's in every photo.",
            "critical_failure": "The vicar blows away, and you're left holding his trousers. Tamsin has to get married by a seagull.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_guard_the_icing",
                                "option": "stand_to_attention",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You once guarded a cake without blinking. A vicar is no harder, and he stays put.",
                },
            ],
        },
        {
            "label": "Stay in the car with the heater on",
            "description": "You can see from here. Sort of.",
            "critical_success": "You watch through the windscreen with a flask of tea. Toasty, safe, and you still catch the kiss.",
            "success": "A cosy wedding from the car park. You clap with the windscreen wipers.",
            "mild_success": "You miss most of it, but you're very warm. Tamsin waves at the car.",
            "mild_failure": "Tamsin notices you're missing and points at the car in the speeches.",
            "failure": "The car is blown into the next field. You're fine, but your aunt is in the car with you now, talking.",
            "critical_failure": "The car battery dies. You're found three hours later, cold, and a bit stuck to the seat.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
        },
        {
            "label": "Give a speech into the wind",
            "description": "Nobody will hear it. That's the beauty.",
            "critical_success": "The wind carries your speech to a fishing boat, which radios it back. Everyone weeps. It's the best speech of the day.",
            "success": "Your speech is lovely, and the wind drowns out the bits you got wrong. Perfect.",
            "mild_success": "People catch every third word. It sounds quite profound like that.",
            "mild_failure": "The wind blows your notes away mid-sentence. You finish with 'and so... yes'.",
            "failure": "The wind drops at exactly the moment you say something rude about the groom.",
            "critical_failure": "The wind snatches your notes and plasters them across the bride's face. She can't see. She walks into the cake.",
            "critical_failure_effects": {"social": -30},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "family_parents_remarry"}],
                        "not_happened": [
                            {
                                "event": "family_parents_remarry",
                                "option": "send_a_card_and_stay_home",
                            }
                        ],
                    },
                    "success": "After your parents' fourth wedding, you can give a speech through anything, including a goose. The wind takes the bits you got wrong.",
                    "mild_success": "You borrow a line from your parents' medieval service. Nobody hears the 'thee's'.",
                    "failure": "The wind drops just as you say that at least this one's only getting married once.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_borrowed_speech",
                                "option": "read_it_anyway",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You once read a stranger's speech at no notice at all. The wind drowns out very little, and it's lovely.",
                },
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Park the car as a windbreak",
            "description": "Somebody sensible has to.",
            "critical_success": "Your parking is so perfect that the air goes still for the vows. Tamsin throws you the bouquet, gently, by hand.",
            "success": "You park sideways against the wind. The vicar can be heard for the first time all day.",
            "mild_success": "It makes the wind a bit weaker. Only the hats go.",
            "mild_failure": "You stall right behind the string quartet.",
            "failure": "You reverse over the confetti and the edge of the cake.",
            "critical_failure": "You leave the handbrake off. The car attends the reception on its own, downhill.",
            "effects": {"social": "+M", "happiness": "+S"},
            "conditions": {"experiences": ["driving"]},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Set up a confetti bucket",
            "key": "rig_a_confetti_bucket",
            "description": "You've done porches. How hard is a cliff?",
            "critical_success": "You've allowed for the wind perfectly. A spiral of confetti circles the couple for the whole vows.",
            "success": "One tug, one gust, and it lands exactly on Tamsin.",
            "mild_success": "Most of it goes to sea, but what lands looks lovely.",
            "mild_failure": "It all comes straight back at you.",
            "failure": "The bucket takes off with the confetti.",
            "critical_failure": "The string catches the vicar.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "happiness": -15,
            },
            "conditions": {
                "happened": [
                    {
                        "event": "wed_chief_of_confetti",
                        "option": "rig_the_porch",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
