# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_victorian_lodger [time_travel/victorian_lodger.py]: rent_him_the_spare_room on a win (in 10 to 25 days)
# --- End of story links ---

# Follows renting Sir Reginald the spare room (time_victorian_lodger): he settles in too well.

EVENT = {
    "id": "time_reginald_at_large",
    "title": "Sir Reginald Stands for Something",
    "description": "Your lodger from 1887 has been reading the local paper over his kippers. He is shocked and angry: there is a pothole, a lack of statues and nobody in charge of hats. This morning Sir Reginald Plumptre-Hastings announces he's going to the town hall to sort it out, and he wants you with him.",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "time_victorian_lodger",
        "outcome": "win",
        "in_days": [10, 25],
        "option": "rent_him_the_spare_room",
    },
    "options": [
        {
            "label": "Go with him and interpret",
            "description": "Somebody has to explain what a bus lane is.",
            "critical_success": "He gives such a speech on potholes that the council fills every one. He insists the biggest be named after you.",
            "success": "With a little translating he gets a pothole mended and a cup of tea. He calls it his greatest moment since the Great Custard of 1884.",
            "mild_success": "The council listens politely to him and writes down 'man in hat'.",
            "mild_failure": "He calls Mayor {mayor} 'my good woman'. It's a man. It's a long afternoon.",
            "failure": "He challenges the parking officer to a duel. You drag him home by his coat.",
            "critical_failure": "He claims the town for Queen Victoria and plants an umbrella. You are listed as his accomplice.",
            "effects": {"social": "+L", "happiness": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Teach him the internet instead",
            "description": "Let him complain like everyone else.",
            "critical_success": "His letters of complaint go viral. A publisher pays for the collection and he gives you half for the lodging.",
            "success": "He takes to it at once and is soon much loved on the local group for his long paragraphs. He pays some money for his food in thanks.",
            "mild_success": "He types one letter a day, with one finger, and prints it out.",
            "mild_failure": "He signs up to nineteen things. They all have your email.",
            "failure": "He gets into an argument with a man called Trevor and won't come down for meals.",
            "critical_failure": "He orders four hundred top hats on your card.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-M"},
        },
        {
            "label": "Say you're busy",
            "description": "He's a grown man. A very grown man. About a hundred and seventy.",
            "critical_success": "He goes alone, returns with a small statue of you 'for services to hats' and pays a month's rent early.",
            "success": "He goes alone and comes home pleased, with a leaflet about recycling.",
            "mild_success": "He goes alone and gets lost. You fetch him from the chip shop.",
            "mild_failure": "He returns with a petition and wants you to get five hundred names.",
            "failure": "You get a call from the library. He is refusing to leave until they get enough books by Dickens.",
            "critical_failure": "He is arrested for waving a kipper at people. You have to vouch for his date of birth.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
