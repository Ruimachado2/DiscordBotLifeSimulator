# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_duvet_cover [home_life/after_home_duvet_cover.py]: sleep_under_a_blanket_instead on a loss (in 2 to 8 days)
# --- End of story links ---

# The Duvet Cover

EVENT = {
    "id": "home_duvet_cover",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Duvet Cover Wrestle",
    "description": (
        "It is laundry day, and the clean duvet cover is waiting on the bed, open at one end like a mouth. "
        "The duvet itself is on the floor, looking smug.\n\n"
        "Somewhere in the next twenty minutes you will be inside the cover, on your knees, shouting at a corner."
    ),
    "options": [
        {
            "label": "Do it the proper way",
            "description": "Turn it inside out, grab the corners, flip it.",
            "critical_success": "The cover flips on at the first go. You stand back, breathless, and make the bed in under a minute. A rare perfect moment.",
            "success": "You get the corners in the right place and the whole thing goes on smoothly. It feels like a small, private victory.",
            "mild_success": "It goes on eventually, with only one lumpy corner. You decide to call that 'cosy'.",
            "mild_failure": "The duvet ends up in a sad bundle at the bottom of the cover. You shake it a lot and the lump moves about.",
            "failure": "You get lost halfway and spend ten minutes inside the cover. When you come out your hair is a complete mess.",
            "critical_failure": "The duvet wins. You are stuck inside it for a full minute and shout for help, and next door's dog barks back.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Stuff it in corner by corner",
            "description": "Slow, patient and sweaty.",
            "critical_success": "Each corner slots in neatly and the cover is smooth as a sheet. You wonder why everyone makes such a fuss.",
            "success": "It takes a while, but the duvet fits. You are hot, damp and quietly pleased.",
            "mild_success": "The corners go in, though one is twisted. You fold it under and nobody will see.",
            "mild_failure": "You lose a corner halfway. Finding it takes the best part of an hour and a small amount of swearing.",
            "failure": "The cover has been put on inside out. You only notice when you lie down on it.",
            "critical_failure": "The duvet tears a seam. You look at the hole and the hole looks back.",
            "checks": {"fitness": 1},
            "effects": {"health": "+XS", "stress": "+XS", "happiness": "+XS"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Sleep under a blanket instead",
            "description": "Who needs a duvet anyway?",
            "critical_success": "The blanket is warm and the night is deep. You wake up like a person in an advert for mattresses.",
            "success": "The blanket works fine. You sleep well and make a note not to deal with duvets for a month.",
            "mild_success": "It is a bit short at the ends, but you tuck your feet and make it work.",
            "mild_failure": "The blanket is a bit scratchy. You sleep, but wake up with a faint print on your cheek.",
            "failure": "It is a cold night and the blanket does not help much. You sleep in socks and a hat.",
            "critical_failure": "You wake at three in the morning, freezing, wearing a tea towel as a scarf and a pair of oven gloves.",
            "checks": {"health": 1},
            "effects": {"stress": "-XS", "health": "-XS"},
        },
        {
            "label": "Ask someone to help",
            "text_variants": [
                {
                    "conditions": {
                        "partner": [
                            "dating",
                            "married",
                        ],
                    },
                    "success": "{partner} takes two corners. You chat the whole time and the job is done in five minutes.",
                    "failure": "You and {partner} end up in an argument about which way is up. You each go off to make tea, separately.",
                },
            ],
            "description": "Two people, one duvet. A recipe for a laugh.",
            "critical_success": "You and your helper get it on in a dance of perfect timing. Afterwards you share a cup of tea and a feeling of triumph.",
            "success": "Four hands make it easy. You chat the whole time and the job is done in five minutes.",
            "mild_success": "Your helper is mostly useful. The cover goes on, and you both agree not to talk about the corner.",
            "mild_failure": "You pull one way and they pull the other. The cover ends up on the wrong end of the duvet.",
            "failure": "You end up in an argument about which way is up. Both of you go off to make tea in separate rooms.",
            "critical_failure": "Your helper gets stuck inside the cover and you laugh so hard you cannot help. They do not forgive you for a week.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S", "stress": "+XS"},
        },
    ],
}
