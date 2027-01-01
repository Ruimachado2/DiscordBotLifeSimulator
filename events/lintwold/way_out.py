# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   lintwold_stowaway [lintwold/pocket_stowaway.py]: any option except stay_in_lintwold_a_little_longer on a win (in 3 to 9 days), if its conditions hold
# --- End of story links ---

# The only way out of Lintwold. It doesn't show itself until the
# character has been there a few days (days_away), then turns up often.

EVENT = {
    "id": "lintwold_way_out",
    "title": "A Crack of Light",
    "place": "lintwold",
    "weight": 6,
    "conditions": {"days_away": {"min": 5}},
    "description": (
        "Between two hills of lint, something glows: a thin, warm line "
        "of light, the shape of a wardrobe door left open a crack. "
        "Beyond it you can hear, very faintly, your own kitchen clock."
    ),
    "options": [
        {
            "label": "Push through the coats",
            "description": "Head down, arms out, and don't stop.",
            "critical_success": "You burst out of the wardrobe into your bedroom, lint in your hair, exactly one second after you left. You feel like you could do anything.",
            "success": "The coats give way and you tumble out onto your bedroom floor. Your tea is still warm. Nobody noticed you were gone.",
            "mild_success": "You fight through a mile of coats and fall out of the wardrobe, exhausted. Home. Fluffy, but home.",
            "mild_failure": "The coats get thicker and thicker until you're back where you started. The light flickers, but it's still there.",
            "failure": "You get tangled in a fur coat and spend the day untangling yourself. The light is gone when you're free.",
            "critical_failure": "You charge at the light, which turns out to be a moth lantern. You knock yourself out on a lint boulder.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"health": -30},
            "sets": {"place": "home", "flags": ["escaped_lintwold", "-lintwold_map"]},
        },
        {
            "label": "Follow the Moth Duchess's map",
            "description": "It's surprisingly clear, for something drawn on laundry.",
            "conditions": {"flags": ["lintwold_map"]},
            "difficulty": "easy",
            "critical_success": "The map leads you down a secret path of shining buttons straight to your wardrobe. A moth waves you off with a hankie.",
            "success": "You follow the map left at the drift, right at the hanger, and step out of your wardrobe at home.",
            "mild_success": "The map is upside down for a while, but you work it out and climb out of the wardrobe with a sigh of relief.",
            "mild_failure": "The map shrinks in the lint rain. You can only read half of it. Not today.",
            "failure": "The map leads you to the Duchess's sock drawer, which is not the way out. She's very cross.",
            "critical_failure": "A gust of static whips the map out of your hand and into a moth's mouth. It eats it. You're stuck for now.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"place": "home", "flags": ["escaped_lintwold", "-lintwold_map"]},
            "failure_sets": {"flags": ["-lintwold_map"]},
        },
        {
            "label": "Shout until someone hears",
            "description": "Someone at home must be near the wardrobe.",
            "critical_success": "A hand reaches in through the coats and pulls you out. It's your neighbour, who was 'just borrowing a jumper'. You don't ask. You're home.",
            "success": "You shout yourself hoarse. The wardrobe door creaks open from the other side and you crawl out, home.",
            "mild_success": "Your shouting carries. Someone opens the wardrobe, screams, slams it, then opens it again. You're out.",
            "mild_failure": "Your voice echoes back off the lint, slightly fluffier. Nobody comes.",
            "failure": "Your shouting wakes a herd of sleeping mothballs. They roll after you for miles. The light fades.",
            "critical_failure": "You shout so hard you lose your voice for days. A moth gives you a cough sweet made of lint. It doesn't help.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"health": "-XS"},
            "sets": {"place": "home", "flags": ["escaped_lintwold", "-lintwold_map"]},
        },
        {
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "lintwold_hanger_woods",
                                "option": "follow_the_humming",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You go back to the hermit for one more chapter, with the light left on. She says it'll come round again. A strange, soft calm settles on you.",
                    "failure": "You set off for the hermit's hut and the lint-storm gets there first. You spend a grey, sneezy night under a coat-hanger tree.",
                }
            ],
            "label": "Stay in Lintwold a little longer",
            "description": "It's peaceful here. Home can wait. It's not going anywhere.",
            "critical_success": "You watch the lint fall all night with the moths, perfectly at peace. You feel more rested than you've been in years.",
            "success": "You sit on a lint hill and watch the light, knowing it'll come back. A strange, soft calm settles on you.",
            "mild_success": "You stay. It's quiet. Nobody wants anything from you here, which is nice for a change.",
            "mild_failure": "You stay, and immediately wonder why. The light goes out. It will come back. Probably.",
            "failure": "You stay and it starts to lint-storm. You spend a grey, sneezy night under a coat-hanger tree.",
            "critical_failure": "You stay and get so cosy you fall asleep in a lint drift. You wake up cold, half buried and full of regret.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "critical_failure_effects": {"health": -25, "happiness": -20},
        },
        {
            "label": "Ride home on the sock flock",
            "description": "They remember who herded them.",
            "conditions": {
                "happened": [
                    {
                        "event": "lintwold_sock_shepherds",
                        "option": "help_him_herd_the_socks",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "The whole flock carries you to the light on a soft woolly tide and tips you gently into bed. Every odd sock in the house now has its pair.",
            "success": "The stripy one leads the way. You hop through the wardrobe door with a sock still clinging to your ankle.",
            "mild_success": "They get you nearly there, then fancy a lie down. You crawl the last bit.",
            "mild_failure": "The socks go left. The light is right.",
            "failure": "They stampede past the door and you watch it shrink.",
            "critical_failure": "They deliver you, with great pride, to the Moth Duchess's dinner table.",
            "effects": {"happiness": "+L"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["escaped_lintwold", "-lintwold_map"]},
        },
    ],
}
