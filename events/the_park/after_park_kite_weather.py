# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_kite_weather [the_park/kite_weather.py]: find_its_owner on a loss (in 2 to 8 days)
# May book:
#   then_park_kite_weather [the_park/then_park_kite_weather.py]: make_them_a_new_tail on a win (in 2 to 8 days)
# --- End of story links ---

# Follows park_kite_weather, when "find_its_owner" went badly.

EVENT = {
    "id": "after_park_kite_weather",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "park_kite_weather",
        "option": "find_its_owner",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Haddock Affair",
    "description": "**Your effort to return the haddock kite went badly**, and the story has grown since. There's a card in the park café window: 'WANTED: person last seen with large fish.'",
    "options": [
        {
            "label": "Explain yourself at the café",
            "description": "The truth, over tea.",
            "critical_success": "Your tale is so good that the café gives you free cake and takes the card down.",
            "success": "They believe you, and the card goes in the bin.",
            "mild_success": "They believe most of it, but not the wind.",
            "mild_failure": "You use your hands too much and knock over a jug.",
            "failure": "Somebody remembers the fish differently, and loudly.",
            "critical_failure": "By the end of your explanation the café thinks you've taken a second kite.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Make them a new tail",
            "description": "A peace offering with bows.",
            "critical_success": "Your tail is so magnificent that the haddock now wins shows, with your name on the ribbon.",
            "success": "A very good tail. The fish flies straighter than ever.",
            "mild_success": "It's a nice tail, a bit heavy.",
            "mild_failure": "You tie your own fingers into it.",
            "failure": "The wind takes the ribbon and leaves you the knots.",
            "critical_failure": "The tail catches the bandstand, and you with it.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Stay away from the top field",
            "description": "Wait until people forget.",
            "critical_success": "You find a sheltered walk by the pond that's much nicer, and by the time you're back nobody cares.",
            "success": "A quiet spell, and the card fades in the window.",
            "mild_success": "You keep away, apart from one nervous peek.",
            "mild_failure": "You miss your usual walk and feel shut in.",
            "failure": "You see fish shapes in every cloud.",
            "critical_failure": "A huge shadow follows you round the duck pond all afternoon.",
            "effects": {"stress": "-S", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
