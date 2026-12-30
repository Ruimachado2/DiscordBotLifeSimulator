# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_replacement_tractor [public_transport/replacement_tractor.py]: lead_the_passengers_in_song on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows bus_replacement_tractor, when "lead_the_passengers_in_song" went badly.

EVENT = {
    "id": "after_bus_replacement_tractor_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "bus_replacement_tractor",
        "option": "lead_the_passengers_in_song",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Phil Remembers",
    "description": "Your **singing on the tractor trailer** was, let us say, not a success. Waiting for another bus, you hear an engine, and there's Phil, offering a lift and making a zipping motion across his lips.",
    "options": [
        {
            "label": "Ride in silence",
            "description": "Not one note",
            "critical_success": "Your silence is so perfect that Phil opens up, shares his flask and drops you at the very door.",
            "success": "A quiet, pleasant ride. Phil nods his approval as you get down.",
            "mild_success": "You're silent except for some humming he pretends not to hear.",
            "mild_failure": "A tune creeps out. He drives more slowly to punish it.",
            "failure": "You sneeze in rhythm and are set down two miles early.",
            "critical_failure": "You burst into song on a hill and he unhitches the trailer.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
        {
            "label": "Ask him to teach you",
            "description": "Learn a proper farm song",
            "critical_success": "Phil has a voice like warm gravy. You duet to town and the bus queue throws coins.",
            "success": "He teaches you all the verses and you get there in high spirits.",
            "mild_success": "You get the chorus. The verses are about turnips and won't stick.",
            "mild_failure": "He sings for the whole journey and you miss your stop.",
            "failure": "Your harmony brings on his hay fever.",
            "critical_failure": "The two of you sing so badly that a herd blocks the lane until dusk.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Walk instead",
            "description": "Your pride has legs",
            "critical_success": "You stride in ahead of the tractor, rosy and triumphant.",
            "success": "A bracing walk, and you sing as loudly as you like.",
            "mild_success": "You make it, a bit late, with sore feet.",
            "mild_failure": "Phil crawls alongside you the whole way, saying nothing.",
            "failure": "It rains sideways.",
            "critical_failure": "You take a short cut through a field and meet its owner: Phil.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
        },
    ],
}
