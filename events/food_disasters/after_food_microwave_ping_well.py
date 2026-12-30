# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_microwave_ping [food_disasters/microwave_ping.py]: order_a_takeaway on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_microwave_ping, when "order_a_takeaway" went well.

EVENT = {
    "id": "after_food_microwave_ping_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_microwave_ping",
        "option": "order_a_takeaway",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Leftover Kingdom",
    "description": "You ordered a takeaway and forgot all about the leftovers in the microwave. When you open the door now, a tiny, mouldy and **surprisingly well organised civilisation** looks back at you. Somebody has made a flag.",
    "options": [
        {
            "label": "Open peace talks",
            "description": "Negotiate the return of the microwave.",
            "critical_success": "They agree to move to a jam jar and name you a hero of the nation.",
            "success": "A fair treaty. You get the microwave on weekdays.",
            "mild_success": "They give you Sundays.",
            "mild_failure": "Talks break down over the turntable.",
            "failure": "Their ambassador spits at you.",
            "critical_failure": "War is declared, and the smell reaches every room.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Scrub the lot",
            "description": "Hot water, rubber gloves, no mercy.",
            "critical_success": "The microwave gleams like new and you find a lost coin under the plate.",
            "success": "All clean, and you feel like a proper adult.",
            "mild_success": "Mostly clean. A faint smell remains.",
            "mild_failure": "It takes all evening and they put up a fight.",
            "failure": "You breathe in something you shouldn't and spend a day in bed.",
            "critical_failure": "You scrub so hard the microwave dies, and you need a new one.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Study them",
            "description": "Keep a notebook and watch history unfold.",
            "critical_success": "Your notes win a prize from a very small science society.",
            "success": "You watch them invent the wheel. It's a pea.",
            "mild_success": "Interesting, though they never do much.",
            "mild_failure": "They notice the notebook and become shy.",
            "failure": "They escape into the cupboard.",
            "critical_failure": "Their empire spreads to the fridge and you throw out a week of shopping.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
