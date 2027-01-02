# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_hut_second_note [seaside/hut_second_note.py]: give_it_a_coat_of_paint, just_have_a_cup_of_tea on a win (in 5 to 14 days)
# --- End of story links ---

# Beach Hut Thirteen

EVENT = {
    "id": "sea_beach_hut",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Beach Hut Thirteen",
    "description": (
        "Somebody has left the key in the door of Beach Hut 13. Inside are two striped chairs, "
        "a kettle, and a note saying 'Yours if you can keep it nice.'"
    ),
    "options": [
        {
            "label": "Give it a coat of paint",
            "description": "Something bold.",
            "critical_success": "It becomes the finest hut on the front. People photograph it and leave tips for the artist.",
            "success": "A cheerful job. The row looks better for it.",
            "mild_success": "You paint three sides before the tin runs out.",
            "mild_failure": "The wind paints most of you instead.",
            "failure": "The hut association does not permit that shade of yellow. You are fined.",
            "critical_failure": "You have painted Hut 12, whose owner is standing right there.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Just have a cup of tea",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_hut_second_note",
                                "option": "send_a_postcard_back",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The neighbours at Hut 12, your pen friends, wave their mugs. An afternoon of doing nothing at all.",
                    "failure": "The door swings shut and locks. The neighbours at Hut 12 think you want to be alone.",
                },
            ],
            "description": "Door open, feet up.",
            "critical_success": "The finest cup of tea ever brewed. You watch the sea and every worry goes out with the tide.",
            "success": "A perfect afternoon of doing nothing at all.",
            "mild_success": "Good tea, chilly knees.",
            "mild_failure": "No milk.",
            "failure": "The door swings shut and locks. You drink your tea in the dark.",
            "critical_failure": "The kettle gives you a shock and your hair stands up all the way home.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "critical_failure_sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Rent it to strangers",
            "description": "By the hour. Discreetly.",
            "critical_success": "Bookings for months. You are the quiet rich boss of the sea front.",
            "success": "A tidy afternoon's takings.",
            "mild_success": "One customer, one coin.",
            "mild_failure": "Your only customer wants to move in.",
            "failure": "The note meant it about keeping it nice. The key vanishes, along with your deposit on a new kettle.",
            "critical_failure": "A wild party before somebody's wedding. There is a good deal less hut than there was, and a bill.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": -250},
        },
        {
            "label": "Invite Hut 12 round",
            "key": "invite_twelve_round",
            "description": "You share biscuits with them now.",
            "critical_success": "The Hut 12 neighbours bring a basket of food and insist on paying towards the kettle for ever.",
            "success": "Four mugs, two huts and a very good afternoon.",
            "mild_success": "They come, and stay rather long.",
            "mild_failure": "You've only the two chairs and there's an awkwardness.",
            "failure": "You start to disagree about where your chairs should go.",
            "critical_failure": "The kettle gives out and takes the friendship with it.",
            "conditions": {
                "happened": [
                    {
                        "event": "sea_hut_second_note",
                        "option": "go_and_have_the_word",
                        "outcome": "win",
                    },
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
