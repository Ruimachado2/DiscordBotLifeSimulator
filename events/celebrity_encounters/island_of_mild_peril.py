# Island of Mild Peril

EVENT = {
    "id": "celeb_island_of_mild_peril",
    "title": "Island of Mild Peril",
    "description": (
        "The people who make the reality show 'Island of Mild Peril' ring you. One of the players has left after an incident with a crab, and the host, Barnaby Gleamwhistle, needs someone new before teatime.\n\nYou'll share a small sandy island with a breakfast TV presenter, a retired darts champion and a goat that was on a cereal box once."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Do every jungle challenge",
            "key": "do_every_jungle_trial",
            "description": "Eat the bugs. Win the stars.",
            "critical_success": "You eat a whole cockroach smoothie without blinking. The nation crowns you Queen or King of the Sandbank and you leave a superstar.",
            "success": "You win stars, meals and the goat's respect. The public vote you through every week.",
            "mild_success": "You do the challenges, but scream so much that you become 'the screamer'. People like the screamer.",
            "mild_failure": "You win half a star and a handful of rice. The goat eats the rice.",
            "failure": "You're locked in a box of eels for a challenge and come out badly bitten and now very afraid of eels.",
            "critical_failure": "The challenge goes wrong and you're pulled up on ropes and dropped out at sea. The goat watches. The goat does not help.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "stress": "+M"},
            "failure_effects": {"health": -25},
            "critical_success_effects": {"money": 1500},
            "deadly": "Voted off a desert island by a seagull with a grudge",
        },
        {
            "label": "Make friends with the goat",
            "key": "form_an_alliance_with_the_goat",
            "description": "It knows things.",
            "critical_success": "You and the goat run the island. You win the show together and the goat gets its own spin-off. You're its manager.",
            "success": "The goat headbutts your rivals off the sandbank one by one. You make the final.",
            "mild_success": "The goat tolerates you. It only eats one of your socks.",
            "mild_failure": "The goat betrays you to the darts champion for a carrot. You never saw it coming.",
            "failure": "The goat eats your bed, your clothes and your contract. You're sent home in a towel.",
            "critical_failure": "The public vote to let the goat choose which player goes home. It chooses you, live, with a look.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+M", "happiness": "+M"},
            "money_gained": {"critical_success": "+L"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "fitness_goat_yoga", "option": "follow_sandra_s_lead"}
                        ]
                    },
                    "success": "You use what Sandra taught you: say nothing and stare until it does the right thing. The goat is yours, and you make the final.",
                    "mild_success": "The goat can tell you've done goat yoga. It tolerates you, and only eats one sock.",
                    "failure": "You try your Sandra pose to win its trust. The goat takes it as a challenge, and you're sent home in a towel.",
                },
            ],
        },
        {
            "label": "Turn it down",
            "description": "You've seen what happens to people on that island.",
            "critical_success": "You say no and the show is stopped the next day after the crab incident goes to court. You feel very wise.",
            "success": "You stay at home, watch the show with snacks and judge everyone. Bliss.",
            "mild_success": "You stay home, though you shout at the telly so much you lose your voice.",
            "mild_failure": "Your replacement becomes a national treasure. Everyone keeps telling you that could have been you.",
            "failure": "They replace you with a cardboard cut-out of you. It wins.",
            "critical_failure": "The cut-out of you gets a book deal, a perfume and a stalker who now thinks you're an impostor.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Become the villain",
            "description": "Villains get the best edits.",
            "critical_success": "You're the most hated person in Britain for two weeks, then people love you for being so bad. You get a pantomime role, a podcast and a gravy advert.",
            "success": "You hide the rice, blame the presenter and wink at the camera. The ratings go through the roof, and so does your fee.",
            "mild_success": "You're a bit of a villain. People boo, but in a fond way.",
            "mild_failure": "You try to be a villain but apologise to everyone straight after. The nation finds you confusing.",
            "failure": "The country hates you. Your mum writes to the papers to say she didn't raise you this way.",
            "critical_failure": "You're booed off the island, booed at the airport and booed by a stranger's parrot on the way home.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+M", "stress": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
    ],
}
