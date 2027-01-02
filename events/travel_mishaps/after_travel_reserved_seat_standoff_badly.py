# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_reserved_seat_standoff [travel_mishaps/reserved_seat_standoff.py]: politely_ask_him_to_move on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows travel_reserved_seat_standoff, when "politely_ask_him_to_move" went badly.

EVENT = {
    "id": "after_travel_reserved_seat_standoff_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_reserved_seat_standoff",
        "option": "politely_ask_him_to_move",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Your Table, I Think",
    "description": "Asking nicely got you nowhere with the man in your train seat, and you've been thinking about it ever since. Now you're at a café, and **someone has sat down at your table**, right on top of your coat.\n\nThis is your moment.",
    "options": [
        {
            "label": "Be firm",
            "description": "No 'sorry'. No 'excuse me, but'.",
            "critical_success": "They leap up, apologise and buy you cake. You feel about nine feet tall.",
            "success": "They move at once. It was that easy.",
            "mild_success": "They move, but take the good chair.",
            "mild_failure": "Your voice cracks, and they pat your hand.",
            "failure": "They stay, and so does your coat, underneath.",
            "critical_failure": "It's their table, their café and, for an awkward moment, their coat.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Share the table",
            "description": "There's room for two.",
            "critical_success": "They're delightful company, and pay the bill for both of you before you can stop them.",
            "success": "A pleasant chat over two pots of tea.",
            "mild_success": "Nice enough, though they eat your biscuit.",
            "mild_failure": "They talk about parking for an hour.",
            "failure": "They assume you're paying.",
            "critical_failure": "They take their shoes off.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Move away, still cross",
            "key": "retreat_and_fume",
            "description": "Drink it standing up.",
            "critical_success": "While standing you spot a note someone dropped on the floor, and leave richer and oddly calm.",
            "success": "You find a better seat by the window.",
            "mild_success": "You drink it quickly and tell yourself it's fine.",
            "mild_failure": "You think of brilliant things to say, but too late.",
            "failure": "You spill your drink down your front while glaring.",
            "critical_failure": "You glare so long that the manager asks you to leave.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
