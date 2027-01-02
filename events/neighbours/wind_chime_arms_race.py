# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_wind_chime_arms_race [neighbours/after_neighbour_wind_chime_arms_race.py]: stay_neutral_and_hang_a_spoon on a win (in 2 to 8 days)
#   after_neighbour_wind_chime_arms_race_badly [neighbours/after_neighbour_wind_chime_arms_race_badly.py]: stay_neutral_and_hang_a_spoon on a loss (in 2 to 8 days)
# --- End of story links ---

# The Wind Chime Arms Race

EVENT = {
    "id": "neighbour_wind_chime_arms_race",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Wind Chime War",
    "description": (
        "The neighbours on your left have hung a wind chime. It's pretty. A day later the neighbours on your right hang a bigger one, a little out of tune. By Friday there are nine chimes, a gong and something that sounds like a cowbell in a bucket.\n\nBoth sides are looking at your porch. They have noticed that it is very empty."
    ),
    "options": [
        {
            "label": "Hang the biggest chime of all",
            "description": "If you can't beat them, be even louder.",
            "critical_success": "Your chime is a deep, golden note that settles the whole street. Both neighbours bow their heads and take theirs down. A local choir asks to use it.",
            "success": "Your chime is lovely and, somehow, in tune with the wind. The street goes quiet with respect.",
            "mild_success": "It's loud, a bit tuneless, but at least it drowns out the cowbell.",
            "mild_failure": "Your chime is stuck on one note. The note is B flat. It is always B flat.",
            "failure": "A storm arrives, and your chime sings for three nights. Nobody sleeps, including you.",
            "critical_failure": "Your chime joins the others and forms a perfect, terrible chord that sets off every car alarm on the street.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "-S"},
        },
        {
            "label": "Organise a street concert",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_opera_wall",
                                "option": "become_their_manager",
                                "outcome": "win",
                            },
                        ],
                    },
                    "mild_success": "Your opera singer warms up over the top of the chimes. It's something.",
                    "success": "You still manage that opera singer. With them in front and nine chimes behind, it's the gig of the year.",
                    "critical_success": "Your opera singer and nine wind chimes get on local radio, and you happily take your manager's share of the money.",
                },
            ],
            "description": "If it's music, let's make it music.",
            "critical_success": "The chimes are tuned, the street plays along and a surprisingly good tune emerges. A local radio person hears it and asks for a recording.",
            "success": "A silly afternoon of chiming and clapping. It's almost a tune, and everyone says it was their idea.",
            "mild_success": "It's more noise than music, but everyone has a nice time and a sausage roll.",
            "mild_failure": "Half the street turns up with kazoos. This helps nobody.",
            "failure": "The concert has no tune, only a long argument about who started it.",
            "critical_failure": "Two neighbours start fighting over a triangle, the musical kind. The concert ends with a hosepipe.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+S"},
        },
        {
            "label": "Buy a pair of earplugs",
            "description": "Peace has a price. It's two pounds.",
            "critical_success": "The earplugs are astonishing. You sleep like a baby, and for once the world is soft and quiet.",
            "success": "Earplugs in, chimes gone. You float through the day in a happy hush.",
            "mild_success": "You can still hear the cowbell, faintly. It's become a sort of friend.",
            "mild_failure": "The earplugs are the wrong size and fall out in the night. The cowbell wins.",
            "failure": "You can't hear the doorbell, the kettle or the smoke alarm. Mostly the smoke alarm.",
            "critical_failure": "You wear them so long you miss a courier, a parcel and a fire practice. Everyone has been shouting at you for an hour.",
            "checks": {"health": 1},
            "effects": {"money": "-XS", "stress": "-M"},
        },
        {
            "label": "Take no side and hang a spoon",
            "key": "stay_neutral_and_hang_a_spoon",
            "description": "One small spoon on a string. Nobody can complain.",
            "critical_success": "The spoon has a perfect little 'tink'. Both neighbours say it's the only good chime on the street. Peace breaks out.",
            "success": "The spoon chimes gently. Nobody feels outdone and everyone feels a bit calmer.",
            "mild_success": "It makes a modest tink. Nobody notices, which is the point.",
            "mild_failure": "The spoon is taken by a magpie. You are back to a bare porch.",
            "failure": "Both neighbours say the spoon is sending a message. They each hang a spoon the next day.",
            "critical_failure": "The spoon whacks you in the head every time you go out. You start to think it's the chime's revenge.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Order the chimes to stop",
            "description": "All chimes down by sunset. Chief's orders.",
            "critical_success": "They're so relieved somebody said it that they hand you the gong as a present.",
            "success": "By sunset there's nothing but birdsong.",
            "mild_success": "Most of them come down, with sighing.",
            "mild_failure": "All but the cowbell comes down.",
            "failure": "They agree, then each waits for the other to go first. It's very windy.",
            "critical_failure": "They take down the chimes and buy drums.",
            "key": "member_chime_ceasefire",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-L",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "difficulty": "easy",
        },
    ],
}
