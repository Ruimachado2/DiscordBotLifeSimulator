# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_kite_weather [the_park/kite_weather.py]: find_its_owner on a win (in 2 to 8 days)
# --- End of story links ---

# Follows park_kite_weather, when "find_its_owner" went well.

EVENT = {
    "id": "after_park_kite_weather_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "park_kite_weather",
        "option": "find_its_owner",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Haddock's Friend",
    "description": "Having gone to the trouble of getting the haddock kite back to an owner, you've been noticed by the **Top Field Kite Society**. They're holding their windy day and have an empty place in the fish-shaped class.\n\nThey hand you a mackerel.",
    "options": [
        {
            "label": "Fly the mackerel",
            "description": "Hold tight.",
            "critical_success": "It soars higher than anything on the field and wins the silver cup, with an envelope to go with it.",
            "success": "A fine flight and a warm round of applause.",
            "mild_success": "It stays up for a respectable minute.",
            "mild_failure": "It nosedives into the tea table.",
            "failure": "You're dragged the length of the field on your stomach.",
            "critical_failure": "The mackerel takes you up and up over the allotments and doesn't stop. The last anyone sees is two shoes and a tail going into a very large cloud.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "deadly": "Lost at altitude, attached to a mackerel",
        },
        {
            "label": "Judge the contest",
            "description": "You know a good fish when you see one.",
            "critical_success": "Your judging is so fair and funny that the Society makes you life president.",
            "success": "A pleasant afternoon of pointing at the sky.",
            "mild_success": "You manage to upset only one person, who flies tiny fish.",
            "mild_failure": "You give the prize to a passing carrier bag.",
            "failure": "The people who fly flatfish say you like haddock best.",
            "critical_failure": "The whole field turns on you, and several kites are flown at your head.",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "critical_failure_effects": {"health": -20, "social": -30},
        },
        {
            "label": "Just watch with a flask",
            "description": "Some wind is for looking at.",
            "critical_success": "It's the loveliest afternoon imaginable, fish drifting in a bright sky, and you feel completely rested.",
            "success": "Very soothing. You nod off contentedly.",
            "mild_success": "Nice, if a bit cold.",
            "mild_failure": "A cod lands in your lap, with a small child attached.",
            "failure": "Your flask blows over and you catch a chill.",
            "critical_failure": "A runaway pike kite wraps you up like a parcel.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "critical_failure_effects": {"stress": 25},
        },
    ],
}
