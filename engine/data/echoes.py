"""
Echoes of the past: which earlier days a card with an "echo" field may
bring up by name (engine/echoes.py).
"""

# The kinds of day a card can bring up, by how the roll went.
ECHO_OUTCOMES = {
    "triumph": {"High success", "Extreme success"},
    "disaster": {"High failure", "Extreme failure"},
}

# Long enough ago to be worth bringing up.
DAYS_TO_ECHO = 12

# Only days out in the world, where other people could have seen or heard:
# nothing private, sad or from another place.
ECHO_CATEGORIES = {
    "adolescence",
    "alien_abduction",
    "allotments",
    "amateur_dramatics",
    "bureaucracy",
    "car",
    "camping",
    "celebrity_encounters",
    "charity_shop",
    "college",
    "daredevils",
    "diy",
    "family_chaos",
    "fitness",
    "food_disasters",
    "freak_accidents",
    "friends",
    "funfair",
    "gadgets",
    "hairdressers",
    "home_life",
    "house",
    "inconveniences",
    "life_admin",
    "internet_fame",
    "inventions",
    "local_radio",
    "money_madness",
    "museum",
    "neighbours",
    "post_office",
    "pub_life",
    "public_transport",
    "school",
    "seaside",
    "seasonal",
    "song_contest",
    "sports_and_competitions",
    "supernatural",
    "swimming_baths",
    "the_park",
    "travel_mishaps",
    "village_fete",
    "waiting_rooms",
    "weather",
    "weddings",
    "weird_jobs",
    "work",
}
