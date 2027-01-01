# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_park_kite_weather [the_park/after_park_kite_weather.py]: find_its_owner on a loss (in 2 to 8 days)
#   after_park_kite_weather_well [the_park/after_park_kite_weather_well.py]: find_its_owner on a win (in 2 to 8 days)
# --- End of story links ---

# Kite Weather

EVENT = {
    "id": "park_kite_weather",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Kite Weather",
    "description": "It's blowing a gale on the top field and someone has abandoned a magnificent kite shaped like a haddock.",
    "options": [
        {
            "label": "Launch the haddock",
            "description": "Born to fly.",
            "critical_success": "It soars so high that a passing pilot reports it. You feel nine years old and unbeatable.",
            "success": "The haddock flies beautifully and children gather to admire.",
            "mild_success": "It flies for a minute, at knee height.",
            "mild_failure": "It loops round and slaps you with its tail.",
            "failure": "The string ties you to a lamp post until a dog walker frees you.",
            "critical_failure": "The haddock takes you up past the trees, past the church and out to sea, where the string snaps. The kite carries on without you.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_sets": {"flags": ["mood_smells_of_fish"]},
            "deadly": "Carried off by a haddock-shaped kite",
        },
        {
            "label": "Find its owner",
            "description": "Someone is missing a haddock.",
            "critical_success": "The owner is a retired kite champion who is so moved that she presses a fat reward into your hand.",
            "success": "You reunite a man and his fish. He is very happy.",
            "mild_success": "You hand it to someone who says it's theirs. Probably.",
            "mild_failure": "Nobody claims it and you carry a giant fish round all afternoon.",
            "failure": "The owner says you bent its fin.",
            "critical_failure": "The owner accuses you of kite theft in front of the whole field and makes you pay for a new tail.",
            "checks": {"social": 1},
            "critical_success_effects": {"money": 150},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -60},
            "critical_failure_effects": {"social": -20},
        },
        {
            "label": "Watch it tumble about",
            "description": "Not your fish.",
            "critical_success": "It takes off by itself and drops a purse of coins at your feet on the way past. Don't ask.",
            "success": "You watch it dance. Very calming.",
            "mild_success": "It's nice until your hat tries to join in.",
            "mild_failure": "The haddock comes for you anyway.",
            "failure": "You get grit in both eyes.",
            "critical_failure": "The haddock wraps round your head and you walk into the bandstand.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
