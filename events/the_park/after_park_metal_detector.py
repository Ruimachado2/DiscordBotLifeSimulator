# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_metal_detector [the_park/metal_detector.py]: fetch_the_keeper on a win (in 2 to 8 days)
# May book:
#   then_park_metal_detector [the_park/then_park_metal_detector.py]: dig_alongside_him on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows park_metal_detector, when "fetch_the_keeper" went well.

EVENT = {
    "id": "after_park_metal_detector",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "park_metal_detector",
        "option": "fetch_the_keeper",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Keeper's Right-Hand Person",
    "description": "**You fetched the park keeper about that beeping flowerbed instead of digging it up yourself**, which he says nobody ever does. He has arrived with two spades and an offer: help him with the whole park.",
    "options": [
        {
            "label": "Dig alongside him",
            "description": "Mind the begonias.",
            "critical_success": "You turn up a jar of old coins, and he insists finder's share goes to you. The council sends thanks.",
            "success": "A happy morning's digging and the neatest bed you've seen.",
            "mild_success": "You find a lot of bottle tops and get a good tan.",
            "mild_failure": "You dig very carefully in the wrong bed.",
            "failure": "You put a spade through a hose and shower the bowls club.",
            "critical_failure": "You dig up the prize roses the day before the judging.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Ask him about the park",
            "description": "He knows everything under it.",
            "critical_success": "He tells you sixty years of secrets and names a bench after your listening.",
            "success": "A grand tour with tea from his flask. You learn a lot.",
            "mild_success": "It's mostly about slugs, but you enjoy it.",
            "mild_failure": "He talks about mulch until dusk.",
            "failure": "You yawn at the wrong moment and he takes it hard.",
            "critical_failure": "He decides you know too much and you're barred from the shed.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Wish him well and go",
            "description": "You only lent a hand once.",
            "critical_success": "He presses a bunch of prize dahlias on you, which brightens the whole week.",
            "success": "A friendly wave and a free afternoon.",
            "mild_success": "He looks a bit let down but says he understands.",
            "mild_failure": "You trip on his spades on the way off.",
            "failure": "He tells the café you're not a joiner-in.",
            "critical_failure": "As you leave, the sprinklers come on in your honour.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
