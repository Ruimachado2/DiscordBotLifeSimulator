# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_twilight_the_fall [twilight/after_twilight_the_fall.py]: crawl_to_the_phone on a loss (in 2 to 8 days)
#   after_twilight_the_fall_well [twilight/after_twilight_the_fall_well.py]: crawl_to_the_phone on a win (in 2 to 8 days)
# --- End of story links ---

# The Fall
# Old age: a tumble at home. Getting up alone is the risky choice.

EVENT = {
    "id": "twilight_the_fall",
    "stages": ["senior"],
    "min_age": 70,
    "weight": 2,
    "title": "A Tumble in the Hallway",
    "description": (
        "One moment you're carrying a cup of tea down the hall. The next, "
        "you're looking at the ceiling, the tea is on the wallpaper, and "
        "your hip is making a noise it has never made before.\n\n"
        "The phone is on the table. The table is very far away."
    ),
    "options": [
        {
            "label": "Shout for the neighbours",
            "description": "Somebody will hear. Probably.",
            "critical_success": "Three neighbours arrive at once, one with biscuits. They get you up, check you over and stay for a cup of tea. You've never felt so looked after.",
            "success": "The neighbour hears and pops round. A bruise, nothing broken, and a new friend.",
            "mild_success": "Someone hears you eventually. It takes an hour, but you're fine.",
            "mild_failure": "Nobody hears for most of the afternoon. You get to know the carpet very well.",
            "failure": "Nobody comes until the postie the next morning. You're stiff, cold and very cross.",
            "critical_failure": "The neighbours think the shouting is the telly and turn theirs up. You lie there all night.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "Two Gym Chads happen to be passing. Big Winston carries you to the sofa like a delicate barbell and weeps with relief.",
                    "critical_success": "Bernadette arrives, lifts you, the wallpaper table and your spirits, and makes a fresh cup of tea. A bruise and nothing more.",
                    "failure": "Nobody comes until Tiny Desmond wonders why you've missed your session. You're stiff, cold and very cross.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+S"},
            "failure_effects": {"health": "-M", "happiness": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Get up by yourself",
            "description": "You've got up from worse. Probably.",
            "critical_success": "You get up in one smooth movement like an action hero. You don't even spill the second cup.",
            "success": "Slowly, carefully, using the radiator, you make it up. Proud and only slightly bruised.",
            "mild_success": "You get up eventually. It takes twenty minutes and a lot of language.",
            "mild_failure": "Halfway up, you go back down. Harder.",
            "failure": "Something in your hip really doesn't like this. You end up in hospital for a week.",
            "critical_failure": "You try to stand, and the hallway spins away for good.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_skydive"]},
                    "success": "'I've jumped out of a plane,' you tell the radiator. Slowly, carefully, you make it up, proud and only slightly bruised.",
                    "mild_failure": "You survived a parachute and you're being beaten by a hall rug. You get up eventually, at an angle.",
                    "failure": "It turns out jumping out of a plane was easier. You end up in hospital for a week, telling the nurses about the plane.",
                },
            ],
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-L"},
            "deadly": "A fall in the hallway, and too proud to shout for help",
        },
        {
            "label": "Crawl to the phone",
            "description": "Slow and steady.",
            "critical_success": "You reach the phone, call for help and order a pizza while you're there. The ambulance crew share it.",
            "success": "You make it to the phone. Help comes quickly and you're checked over at home.",
            "mild_success": "It takes ages, but you get there. A sore knee, nothing worse.",
            "mild_failure": "You make it to the phone and dial the speaking clock by mistake. Four times.",
            "failure": "The phone cord is just too short. You're found hours later.",
            "critical_failure": "You reach the phone and pull the whole table down on yourself.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M"},
            "money_lost": {"critical_success": "-XS"},
        },
        {
            "label": "Have a little lie-down",
            "description": "The carpet is surprisingly comfy.",
            "critical_success": "You have the best nap of your life. When you wake up, your hip has sorted itself out.",
            "success": "You rest, gather yourself and get up gently an hour later. Fine.",
            "mild_success": "You nap, wake up stiff, and get up with a groan. No harm done.",
            "mild_failure": "You wake up in the dark, stiff all over.",
            "failure": "A night on the hall floor does your back no favours at all.",
            "critical_failure": "A neighbour's cat gets in and sleeps on your chest all night. You can't breathe, but you don't want to disturb it.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
