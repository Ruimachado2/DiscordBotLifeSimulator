# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_insured_to_yourself [post_office/insured_wardrobe.py]: offer_to_translate on mild failure (in 3 to 9 days)
# --- End of story links ---

# Geese at the Counter

EVENT = {
    "id": "post_geese_in_the_queue",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Geese at the Counter",
    "description": "Four geese are at the only open window with a parcel the size of a wardrobe. They've been discussing insurance for fifty minutes.",
    "options": [
        {
            "label": "Offer to translate",
            "description": "You speak a little honk. Maybe.",
            "critical_success": "Your honk is flawless. They're enchanted, let you go first and tip you for your services.",
            "success": "Somehow you get the insurance sorted and they give you a solemn nod.",
            "mild_success": "You help them with the postcode and no more.",
            "mild_failure": "You've insured the parcel to yourself.",
            "failure": "You honk something about their mother. Every beak turns.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "You start a diplomatic incident and are followed home at a stately pace.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_effects": {
                "stress": 20,
                "health": "-XS",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_insured_to_yourself",
                                "option": "keep_it_safe_until_they_call",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word has got round that you mind wardrobes for geese. They let you sort the insurance and give a solemn nod.",
                    "failure": "You mention wardrobes. It was the wrong thing to mention. Every beak turns.",
                },
                {
                    "conditions": {
                        "flags": ["wanted_geese"],
                    },
                    "success": "You sort out their insurance so well that, though they clearly know your face, today they give a solemn nod.",
                    "failure": "One of them recognises you mid-honk. Every beak turns.",
                },
            ],
        },
        {
            "label": "Tut loudly",
            "description": "It's the British way.",
            "critical_success": "Your tut is so perfectly judged that the geese apologise, and the queue lifts you shoulder high.",
            "success": "They hurry up, a little embarrassed.",
            "mild_success": "They hear, and go slightly slower.",
            "mild_failure": "They tut back, in unison.",
            "failure": "One goose turns and writes something about you in a notebook.",
            "critical_failure": "The geese take your own parcel as a fine for tutting and won't give it back.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["item_goose_crown"],
                    },
                    "success": "They see who's tutting, remember the fight and hurry up, very embarrassed.",
                    "failure": "A goose who wasn't impressed by your crown turns and writes something about you in a notebook.",
                },
            ],
        },
        {
            "label": "Come back another day",
            "description": "Life's too short.",
            "critical_success": "On the way out you find an unclaimed winning scratch card stuck to your shoe.",
            "success": "You have a nice stroll and a bun instead.",
            "mild_success": "You come back later. They're still there.",
            "mild_failure": "You come back to find it closed for goose lunch.",
            "failure": "You miss the last post and the birthday it was for.",
            "critical_failure": "You trip over their parcel on the way out and the box, as big as a wardrobe, lands on your foot.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Read them the shipping forecast",
            "description": "Zog's forecast, of course.",
            "critical_success": "It calms them so much that they sort out their insurance, let you go first and tip you for the reading.",
            "success": "Four geese close their eyes. By 'moderate or good' the parcel is sorted.",
            "mild_success": "They move along, mildly seasick.",
            "mild_failure": "They know nothing of Zog and want it explained.",
            "failure": "You say 'gales'. They get ready for the storm, wings out, across the whole shop.",
            "critical_failure": "One of them has a cousin in Zog with a complaint about your forecasts.",
            "conditions": {
                "happened": [
                    {
                        "event": "alien_sea_area",
                        "option": "take_the_job_seriously",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
