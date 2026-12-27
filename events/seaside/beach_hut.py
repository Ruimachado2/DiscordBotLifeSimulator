# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_hut_second_note [seaside/hut_second_note.py]: any option except rent_it_to_strangers on a win (in 5 to 14 days)
# --- End of story links ---

# Beach Hut Thirteen

EVENT = {
    "id": "sea_beach_hut",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Beach Hut Thirteen",
    "description": (
        "Somebody has left the key in the door of Beach Hut 13. Inside are two striped chairs, "
        "a kettle, and a note saying 'Yours if you can keep it nice.'"
    ),
    "options": [
        {
            "label": "Give it a coat of paint",
            "description": "Something bold.",
            "critical_success": "It becomes the finest hut on the front. People photograph it and leave tips for the artist.",
            "success": "A cheerful job. The row looks better for it.",
            "mild_success": "You paint three sides before the tin runs out.",
            "mild_failure": "The wind paints most of you instead.",
            "failure": "The hut association does not permit that shade of yellow. You are fined.",
            "critical_failure": "You have painted Hut 12, whose owner is standing right there.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Just have a cup of tea",
            "description": "Door open, feet up.",
            "critical_success": "The finest cup of tea ever brewed. You watch the sea and every worry goes out with the tide.",
            "success": "An afternoon of perfect nothing.",
            "mild_success": "Good tea, chilly knees.",
            "mild_failure": "No milk.",
            "failure": "The door swings shut and locks. You drink your tea in the dark.",
            "critical_failure": "The kettle gives you a shock and your hair stands up all the way home.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "critical_failure_sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Rent it to strangers",
            "description": "By the hour. Discreetly.",
            "critical_success": "Bookings for months. You are the quiet tycoon of the promenade.",
            "success": "A tidy afternoon's takings.",
            "mild_success": "One customer, one coin.",
            "mild_failure": "Your only customer wants to move in.",
            "failure": "The note meant it about keeping it nice. The key vanishes, along with your deposit on a new kettle.",
            "critical_failure": "A stag party. There is no hut any more, only a bill.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
