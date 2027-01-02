# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_goose_in_the_pool [swimming_baths/goose_in_the_pool.py]: race_it on mild success (in 2 to 8 days)
# --- End of story links ---

# The Booked Rematch

EVENT = {
    "id": "swim_goose_rematch",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "Lane Four, Booked in Your Name",
    "description": "The leisure centre rings. Lane four has been booked for seven o'clock, 'for the rematch', under your name. The signature is a wet footprint.",
    "followup_only": True,
    "after": {
        "event": "swim_goose_in_the_pool",
        "option": "race_it",
        "outcome": "mild_success",
        "in_days": [2, 8],
    },
    "options": [
        {
            "label": "Race it properly this time",
            "description": "No ties this time.",
            "critical_success": "You win by a length. The goose shakes your hand with its whole wing and never mentions it again.",
            "success": "You win by a clear beak. It accepts it, which is all you ever wanted.",
            "mild_success": "You win by so little that you both look at the lifeguard, who looks at the ceiling.",
            "mild_failure": "It wins, narrowly, and wants best of five.",
            "failure": "It wins by a length and has brought family to see it.",
            "critical_failure": "You collide at the turn. Forty geese in swim caps rise from the spectator seats.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 15},
            "standing": {"critical_failure": {"geese": "-1"}, "critical_success": {"geese": "+1"}},
        },
        {
            "label": "Concede with a speech",
            "description": "Spare everyone.",
            "critical_success": "Your speech is so gracious that the goose weeps and gives you its spare swim cap and a place at the family table, briefly.",
            "success": "It hears you out, nods and calls the matter closed.",
            "mild_success": "It accepts, but would have preferred to hear it in goose.",
            "mild_failure": "It finds the speech long and swims a length during it.",
            "failure": "It takes your concession as sarcasm.",
            "critical_failure": "You use a word that means something dreadful in goose.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "standing": {"critical_failure": {"geese": "-1"}, "critical_success": {"geese": "+2"}},
        },
        {
            "label": "Say you have a verruca",
            "description": "Nobody argues with a verruca.",
            "critical_success": "The goose backs away in real sympathy and sends a card.",
            "success": "It takes one look at your foot, unexamined, and calls the whole thing off.",
            "mild_success": "It postpones, and will ask after your foot for some time.",
            "mild_failure": "It asks to see.",
            "failure": "It fetches the man with the torch.",
            "critical_failure": "The man with the torch actually finds one.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"stress": 15},
            "standing": {"critical_success": {"geese": "+1"}},
        },
    ],
}
