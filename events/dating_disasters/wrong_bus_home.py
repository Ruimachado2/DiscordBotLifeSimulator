# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_wrong_bus_home [dating_disasters/after_date_wrong_bus_home.py]: pretend_you_live_in_the_next_village on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Wrong Bus Home

EVENT = {
    "id": "date_wrong_bus_home",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Wrong Bus Home",
    "description": (
        "The date went well. Almost suspiciously well. You walk your date to "
        "the bus stop, and a bus pulls up, and your date says 'this is mine' "
        "and gets on.\n\n"
        "It is your bus too. It's the only bus. The driver says it goes all "
        "the way to the depot, by way of every village in the county, and "
        "your date looks at you across the empty seats, smiling nervously."
    ),
    "options": [
        {
            "label": "Sit next to them",
            "description": "It's a long ride. Make it count.",
            "critical_success": "You talk for two hours and by the time the bus reaches the depot you have another date planned, and the driver has a bet on you.",
            "success": "The bus ride turns out to be the best bit of the evening. You swap stories and a bag of crisps.",
            "mild_success": "You chat politely until stop nine, then run out of things to say and enjoy the view together.",
            "mild_failure": "You sit down and the seat is damp. You make conversation about the weather for forty minutes.",
            "failure": "You say something clumsy and the silence lasts through eleven villages.",
            "critical_failure": "You fall asleep on their shoulder and wake up in the depot, covered in dribble and a bus driver's hat.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Pretend you live in the next village",
            "conduct": "shifty",
            "description": "Get off at the first chance. Just not here.",
            "critical_success": "Your fake village is called Little Wibbling, and your date has a cousin there. They ask you for a tour. You manage to bluff it completely.",
            "success": "You get off in a random village and wave goodbye, like a mysterious film character. They think it's very cool.",
            "mild_success": "You get off at the next stop. It's a field. It's a pleasant field.",
            "mild_failure": "You get off in the middle of nowhere and have to wait forty minutes for the next bus, in the rain.",
            "failure": "Your date gets off with you, saying 'I love that village'. You do not know a single thing about it.",
            "critical_failure": "The village doesn't exist and the bus driver says so loudly. Your date laughs, then stops, then asks about your actual home.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Sing with the driver",
            "description": "He's started singing. Go with it.",
            "critical_success": "You and the driver harmonise perfectly and the whole bus joins in. Your date is wiping tears of laughter and joy.",
            "success": "You belt out a chorus and the driver cheers. Your date joins in on the second verse.",
            "mild_success": "You sing half of it, and hum the rest. The driver nods kindly.",
            "mild_failure": "You pick the wrong key, and your date is gently, politely, still.",
            "failure": "The driver finds your voice upsetting and stops the bus. Everyone looks at you.",
            "critical_failure": "The driver pulls over and asks you to stop singing. Your date gets out first, to 'stretch their legs', and doesn't come back on.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            # "happened" needs every entry, so there's one variant for each song
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_ferry_karaoke", "option": song}]},
                    "success": "After the night ferry, a bus is nothing. You give them the whole number, encore and all, and your date joins in.",
                    "mild_success": "You sing the ferry song. The driver knows it, and has opinions.",
                    "failure": "You try the ferry song. The driver was on that ferry. He stops the bus.",
                }
                for song in ("sing_a_power_ballad", "do_a_duet_with_the_host", "sing_a_sea_shanty")
            ],
        },
        {
            "label": "Hop off and walk",
            "description": "You'll get home eventually.",
            "critical_success": "You walk home under a lovely moon, find a pound coin and a friendly fox, and feel wonderfully free.",
            "success": "The walk is cold but refreshing. Your date texts you a smiley before you're even home.",
            "mild_success": "You walk part of the way and flag down a lift. It's fine.",
            "mild_failure": "You walk three miles and your shoes start to protest.",
            "failure": "You get lost on a footpath and end up at a farm gate being stared at by a cow.",
            "critical_failure": "You wander into a field of very large, very curious sheep who follow you home for miles.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_gained": {"critical_success": 1},
        },
    ],
}
