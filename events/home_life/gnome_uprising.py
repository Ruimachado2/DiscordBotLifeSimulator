# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   home_gnome_pond [home_life/gnome_pond.py]: negotiate_through_the_megaphone on a big win (in 6 to 14 days)
# --- End of story links ---

# The Gnome Uprising

EVENT = {
    "id": "home_gnome_uprising",
    "faction": "neighbours",
    "once": True,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Gnome Uprising",
    "description": (
        "You wake to find every garden gnome on the street standing on "
        "your lawn, facing your house. There are sixty of them. Yesterday "
        "you had two.\n\n"
        "The one at the front has a tiny megaphone. Its fishing rod has "
        "been sharpened into a spear. They want the bird bath. They want it "
        "now."
    ),
    "options": [
        {
            "label": "Mow straight through them",
            "description": "Ride-on mower. Full throttle.",
            "critical_success": "You scatter the gnome army in one glorious charge. The street cheers from behind its curtains. You are the lawn's protector.",
            "success": "You drive the gnomes back to their own gardens. A few have lost their hats, but nobody's hurt.",
            "mild_success": "You win, but the mower is full of tiny fishing rods and makes a sad noise now.",
            "mild_failure": "The gnomes jam the mower with a wheelbarrow. You're stuck in the middle of the lawn, surrounded.",
            "failure": "The gnomes flip the mower. You land in the rose bed, prickly and outnumbered.",
            "critical_failure": "The gnomes steer your own ride-on mower back over you. It's the last lawn you ever mow.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
            "deadly": "Run over by their own ride-on mower during the gnome war",
            "money_lost": {"mild_success": "-S"},
        },
        {
            "label": "Give them the bird bath",
            "conduct": "kind",
            "description": "It's just a bird bath. Let them have it.",
            "critical_success": "The gnomes carry off the bird bath in a glorious procession. In return, they guard your garden forever. Not a single slug survives.",
            "success": "The gnomes take the bird bath and leave peacefully. Your lawn is quiet. The birds are a bit annoyed.",
            "mild_success": "They take the bird bath, and also a plant pot. You let it go.",
            "mild_failure": "They take the bird bath, then come back for the shed.",
            "failure": "Giving in only encourages them. By the weekend, they've taken the patio furniture and your house keys.",
            "critical_failure": "They take the bird bath, crown a gnome king in it, and say your garden is now its own country. You need a passport to get to your bins.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-L", "mild_failure": "-M", "mild_success": "-XS"},
        },
        {
            "label": "Negotiate through the megaphone",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "war_battle",
                                "option": "charge_in_with_a_bin_lid",
                                "outcome": "win",
                            },
                        ],
                    },
                    "mild_success": "The leader recognises the hero of Cherry Close, and only takes half the lawn.",
                    "success": "The leader recognises you from the battle. Sixty gnomes remove their hats, accept a little pond and go.",
                    "critical_success": "'Some of us served in that war,' says the megaphone. 'Mostly as ammunition.' They settle for a little pond and swear to guard your lawn for ever.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_rocket_boots",
                                "option": "test_them_on_a_garden_gnome_first",
                                "outcome": "win",
                            },
                        ],
                    },
                    "mild_success": "The front gnome is singed and has not forgotten the boots. He settles for a small pond.",
                    "failure": "The front gnome removes his hat to show the scorch marks from your rocket boots. There will be no talks. War on next door.",
                    "critical_failure": "It's the gnome from the rocket boots. He's been planning this ever since. By lunch, your shed belongs to him.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_dog_walker_circle",
                                "option": "join_the_gossip",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You trade them a bit of gossip from the big oak and a little pond. They accept and leave.",
                },
            ],
            "description": "Every gnome has a price.",
            "critical_success": "You and the gnome leader agree on a peace deal. Your garden becomes the gnomes' official meeting place, and they weed it every night. One small line mentions a pond.",
            "success": "You promise them a little pond. They accept and leave. Talking wins.",
            "mild_success": "You agree on shared use of the bird bath. Tuesdays and Thursdays are theirs.",
            "mild_failure": "The gnome leader doesn't like your tone and the talks break down.",
            "failure": "The gnomes misunderstand you completely and declare war on next door instead. Next door blames you.",
            "critical_failure": "Your voice through the megaphone sets off every car alarm on the street. The gnomes take that as a declaration of war.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Hide indoors until they leave",
            "description": "They're gnomes. How long can they stand there?",
            "critical_success": "The gnomes get bored, play a game of football on your lawn and leave a thank-you note. Lovely little things.",
            "success": "After a day of standing, the gnomes give up and go home. You come out to a very trampled lawn.",
            "mild_success": "Most of them go home. Three stay, staring at your window. You learn to live with it.",
            "mild_failure": "The gnomes stay for a week. You order all your food to the back door.",
            "failure": "The gnomes get in through the cat flap. You find one in your slipper, then twelve.",
            "critical_failure": "The gnomes move in. They're in the kitchen now. They've rearranged the cupboards. You can't find anything.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
        },
        {
            "label": "Rev the turbo scooter at them",
            "description": "At eighty miles an hour, they'll listen.",
            "critical_failure": "The scooter changes sides. It leads the gnomes back up your drive at full speed.",
            "failure": "The scooter refuses to move and beeps at you in front of sixty gnomes.",
            "mild_failure": "You do one lap. They're more curious than frightened.",
            "mild_success": "The gnomes move back to the pavement and think again.",
            "success": "One rev and they scatter to their own gardens, hats flying.",
            "critical_success": "The gnomes are so impressed that they ask for rides, pay per lap and swear loyalty.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "item_turbo_scooter",
                ],
            },
        },
    ],
}
