"""
Personality: every new life rolls a random score from -2 to +2 on each
scale below, so no two lives play the same. 0 is balanced (not shown),
1 is mild, 2 is strong ("Very outgoing"). Negative scores lean to the
"low" side, positive ones to the "high" side.

Every number in a scale is per point of score, so a score of -2 applies
it twice in the other direction:

    checks       added to rolls that check these stats (like traits)
    normals      moves where a stat settles each day (engine DRIFT)
    categories   how much likelier events of these categories are
                 (+0.25 per point; never less than a quarter as likely)

Some scales also have one special effect, used by name in the engine:

    lonely_below    shifts the social level below which you feel lonely
    wages           share of extra (or less) pay
    hard_options    added to the roll of hard options, taken off easy
                    ones (daring people get bored by safe choices)
    lifestyle       share of extra (or less) spending on treats, and
    treat_joy       the happiness those treats bring (big spenders only)

Cards can test a personality in conditions,
{"personality": {"outgoing": {"min": 1}}}, and change it with "sets",
{"personality": {"daring": "+1"}}.
"""

# How likely each score is when a life starts (they add up to 1).
SCORE_CHANCES = {-2: 0.1, -1: 0.2, 0: 0.4, 1: 0.2, 2: 0.1}

SCORE_MIN, SCORE_MAX = -2, 2

PERSONALITY = {
    "outgoing": {
        "low": "Shy",
        "high": "Outgoing",
        "low_description": "Happy alone; rarely lonely, awkward with people",
        "high_description": "Lights up a room; needs company to be happy",
        "emoji": "🗣️",
        "checks": {"social": 1},
        "normals": {"social": 6},
        "categories": {"friends": 0.25, "dating_disasters": 0.25,
                       "celebrity_encounters": 0.25, "internet_fame": 0.25},
        "lonely_below": 10,
    },
    "cheerful": {
        "low": "Grumpy",
        "high": "Cheerful",
        "low_description": "Expects the worst, and is rarely disappointed",
        "high_description": "Bounces back from anything",
        "emoji": "😄",
        "checks": {"happiness": 1},
        "normals": {"happiness": 6, "stress": -3},
        "categories": {"family_chaos": 0.15, "neighbours": -0.15},
    },
    "curious": {
        "low": "Easily bored",
        "high": "Curious",
        "low_description": "Would rather not know, thanks",
        "high_description": "Pokes at everything, reads the instructions",
        "emoji": "🔍",
        "checks": {"intelligence": 1},
        "normals": {"intelligence": 5},
        "categories": {"school": 0.25, "college": 0.25, "inventions": 0.25,
                       "time_travel": 0.25, "alien_abduction": 0.25},
    },
    "active": {
        "low": "Couch potato",
        "high": "Sporty",
        "low_description": "Relaxed, unhurried, out of breath on stairs",
        "high_description": "Always moving; can't sit still",
        "emoji": "🏃",
        "checks": {"health": 1},
        "normals": {"stress": 2},
        "categories": {"sports_and_competitions": 0.25,
                       "travel_mishaps": 0.25, "home_life": -0.15},
    },
    "driven": {
        "low": "Laid-back",
        "high": "Driven",
        "low_description": "Works to live; never stressed about it",
        "high_description": "Ambitious, well paid, always a bit tense",
        "emoji": "💼",
        "normals": {"stress": 4},
        "categories": {"work": 0.25, "weird_jobs": 0.25,
                       "money_madness": 0.25},
        "wages": 0.10,
    },
    "daring": {
        "low": "Cautious",
        "high": "Daring",
        "low_description": "Good at safe choices, hates risky ones",
        "high_description": "Thrives on risky choices, bored by safe ones",
        "emoji": "🎢",
        "categories": {"supernatural": 0.25, "mutant_spider": 0.25,
                       "sports_and_competitions": 0.15},
        "hard_options": 1,
    },
    "spender": {
        "low": "Thrifty",
        "high": "Big spender",
        "low_description": "Counts every penny, good with money",
        "high_description": "Treats themselves, and enjoys it",
        "emoji": "💸",
        "checks": {"money": -1},
        "categories": {"money_madness": 0.15, "food_disasters": 0.25},
        "lifestyle": 0.5,
        "treat_joy": 1,
    },
}
