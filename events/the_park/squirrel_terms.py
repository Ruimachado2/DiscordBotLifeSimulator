# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_squirrel_keys [the_park/squirrel_keys.py]: trade on high failure (in 2 to 6 days)
# --- End of story links ---

# What the five squirrels wanted.

EVENT = {
    "id": "park_squirrel_terms",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Squirrels Have Demands",
    "after": {
        "event": "park_squirrel_keys",
        "option": "trade",
        "outcome": "failure",
        "in_days": [2, 6],
    },
    "description": "A leaf has been nailed to your door with an acorn. It's from the squirrels you tried to trade with, all five of them, and at the top it says DEMANDS. Item one is peanuts. Item two is also peanuts.",
    "options": [
        {
            "label": "Read every word",
            "key": "read_the_small_print",
            "text_variants": [
                {
                    "conditions": {"cast": {"hamster": {"min": 1}}},
                    "success": "Gerald reads it over your shoulder and taps item six: the demands end if anyone reads them.",
                    "failure": "Gerald reads it over your shoulder, signs on your behalf and now you owe them a walnut tree.",
                },
            ],
            "description": "There's a lot of it, very small.",
            "critical_success": "You find a mistake in item nine. The squirrels are so impressed that they pay you, in coins from under the bandstand.",
            "success": "Item six says the demands end if anyone reads them. Nobody ever had.",
            "mild_success": "You get the peanuts down from a sack to a bag.",
            "mild_failure": "You agree to something about your gutters.",
            "failure": "You sign on the wrong leaf and now owe them a walnut tree.",
            "critical_failure": "By item twelve you have somehow given them the spare room.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Pay the first peanut",
            "description": "Peace has a price.",
            "critical_success": "One very good peanut settles everything. They leave a conker on your step every week.",
            "success": "They take the bag and tear up the leaf.",
            "mild_success": "They take the bag and keep the leaf, just in case.",
            "mild_failure": "Word spreads. Now there are nine of them.",
            "failure": "They say the peanuts were salted and the deal is off.",
            "critical_failure": "They take the peanuts, the bag and the shopping it was in.",
            "effects": {"stress": "-M", "money": "-XS"},
        },
        {
            "label": "Put the leaf in the compost",
            "description": "No terms, no problem.",
            "critical_success": "The squirrels respect someone who won't give in, and never trouble you again.",
            "success": "Nothing happens. They were only pretending.",
            "mild_success": "One of them glares at you for a week.",
            "mild_failure": "Your bins are gone through, methodically.",
            "failure": "Something buries a chestnut in every plant pot you own.",
            "critical_failure": "You wake to find the leaf back on the door, and on every other door, with your name on.",
            "difficulty": "hard",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
        },
    ],
}
