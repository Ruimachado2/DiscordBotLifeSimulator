# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   vamp_loft_couple [vampire/loft_couple.py]: knock_on_a_stranger_s_door on high success (in 4 to 12 days)
# --- End of story links ---

# The Clocks Went Forward
# Nobody told you. The sun is rising an hour early.

EVENT = {
    "id": "vamp_clocks_forward",
    "forms": ["vampire"],
    "weight_grows": 0.3,
    "no_tokens": True,
    "title": "The Clocks Went Forward",
    "description": (
        "You're strolling home from a lovely evening out, humming. You "
        "have a whole hour before dawn.\n\n"
        "Then a bird starts singing. Then another. Your phone buzzes: "
        "'Reminder: the clocks went forward last night.' The sky is "
        "going pink. You are twenty minutes from home."
    ),
    "options": [
        {
            "label": "Run for it",
            "text_variants": [
                {
                    "conditions": {"fitness": {"min": 70}},
                    "success": "All that training pays off. You make it home with seconds to spare and barely out of breath, which you don't have anyway.",
                    "mild_success": "Your legs are superb. Your ears are not. They're crispy for a week.",
                }
            ],
            "description": "Every second counts.",
            "critical_success": "You sprint home faster than you've ever moved and dive into your coffin as the first ray hits the doormat. Personal best.",
            "success": "You make it home with seconds to spare, a little steamy round the edges.",
            "mild_success": "You get home, but your ears are slightly toasted. They're crispy for a week.",
            "mild_failure": "You make it, but you're smoking like burnt toast. The neighbours call the fire brigade.",
            "failure": "The sun catches you on the doorstep. You fall into your coffin a little on fire.",
            "critical_failure": "You take a shortcut through the park, which is very open and very sunny. You arrive home as mostly smoke.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "health": "-S"},
            "failure_effects": {"health": -30},
            "deadly": "Fell in the hallway, and was too proud to shout for help",
        },
        {
            "label": "Hide in a wheelie bin",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "neighbour_bin_tribunal"}]},
                    "success": "A long, smelly day in a wheelie bin, put out on the correct day. You've faced the tribunal; you know the calendar. You survive.",
                    "mild_failure": "It's bin day, and Mr Pemberton has noticed a bin put out early. You're wheeled off as evidence and nearly into the lorry.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_something_unzipping",
                                "option": "pull_the_sleeping_bag_over_your_head",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You pull the lid down, as you once did a sleeping bag. If you can't see the sun, it can't see you.",
                },
            ],
            "description": "Dark, small and slightly smelly.",
            "critical_success": "The bin is the cosiest, darkest place you've ever slept. Nobody bothers you all day. You wake up refreshed.",
            "success": "A long, smelly day in a wheelie bin. You survive. That's what matters.",
            "mild_success": "You survive, but a fox joins you around lunchtime. You share the space.",
            "mild_failure": "It's bin day. You're wheeled to the kerb and nearly into the lorry.",
            "failure": "The bin lorry takes you. You spend the day at the tip under a mattress.",
            "critical_failure": "Someone opens the lid to put in a pizza box at noon. You get a faceful of daylight and a slice of pepperoni.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M", "happiness": "-M"},
        },
        {
            "label": "Knock on a stranger's door",
            "description": "Please, I just need somewhere dark for the day.",
            "critical_success": "A sweet old lady lets you in, puts you in her airing cupboard and brings you a hot water bottle. You visit every week now.",
            "success": "A young couple lets you sleep in their loft. They think you're just a goth with a hangover.",
            "mild_success": "They let you in, but you have to sleep under the stairs with the hoover.",
            "mild_failure": "They let you in, then open all the curtains to 'brighten the place up'. You spend the day under the sofa.",
            "failure": "They slam the door in your face. You have to try three more houses with your coat over your head.",
            "critical_failure": "You knock on the Vampire Hunters' Guild's front door. They're delighted to see you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Knocked on the wrong door at dawn. It was the vampire hunters' clubhouse",
        },
        {
            "label": "Bury yourself in a flowerbed",
            "description": "Old-fashioned, but it works.",
            "critical_success": "You dig in, sleep beautifully among the tulips and wake up smelling of roses. The park keeper never knew.",
            "success": "A day underground. Peaceful, if a bit wormy.",
            "mild_success": "You survive, but a dog digs up one of your feet and runs off with your shoe.",
            "mild_failure": "The council plants new bulbs on top of you at noon. You get daffodils in your ears.",
            "failure": "A park keeper waters the flowerbed. Repeatedly. You wake up as mud.",
            "critical_failure": "A school class plants a tree on you for a charity event. You're stuck there until autumn.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M", "happiness": "-S"},
        },
        {
            "label": "Ring Morwenna",
            "description": "She has a car with blacked-out windows. She says it's for work.",
            "critical_success": "She's there in three minutes with a flask of something warm. You spend the day in her spare coffin and stay up chatting.",
            "success": "She picks you up, gives you a disappointed look and drives you home under a tartan blanket.",
            "mild_success": "She gets you home, via a Guild coffee morning where you hide under the blanket for an hour.",
            "mild_failure": "She stops to tell you about her week, at length, as the sun comes through the sunroof.",
            "failure": "She's on a job on the other side of town, and sends a kind text. You end up under a hedge.",
            "critical_failure": "She answers on speaker, in the Guild minibus. Everyone says hello.",
            "conditions": {
                "happened": [
                    {
                        "event": "vamp_morwenna_calls",
                        "option": "cook_her_dinner_at_yours",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -20, "stress": "+M"},
        },
    ],
}
