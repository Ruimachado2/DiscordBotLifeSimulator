# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_replacement_tractor [public_transport/replacement_tractor.py]: lead_the_passengers_in_song on a win (in 2 to 8 days)
# May book:
#   then_bus_replacement_tractor [public_transport/then_bus_replacement_tractor.py]: make_phil_sing_the_solo on a win (in 2 to 8 days)
# --- End of story links ---

# Follows bus_replacement_tractor, when "lead_the_passengers_in_song" went well.

EVENT = {
    "id": "after_bus_replacement_tractor",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "bus_replacement_tractor",
        "option": "lead_the_passengers_in_song",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Trailer Choir",
    "description": "That singalong on the back of Phil's tractor **got other people singing**, and it has not been forgotten. A note arrives: would you lead a tune at the village show?",
    "options": [
        {
            "label": "Take the stage",
            "description": "Same song. Bigger trailer.",
            "critical_success": "The whole field sings back to you, and the organiser presses a fee into your hand.",
            "success": "A rousing number and a warm cheer.",
            "mild_success": "A thin start, a strong finish.",
            "mild_failure": "You forget the second verse.",
            "failure": "A sheep is louder than you.",
            "critical_failure": "The stage is a trailer, and somebody drives it off with you still singing.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Make Phil sing the solo",
            "description": "Every choir needs a secret weapon.",
            "critical_success": "Phil brings the field to tears, and buys you a pie for believing in him.",
            "success": "He sings, they clap and you bask in it.",
            "mild_success": "He sings very quietly, but well.",
            "mild_failure": "He will only sing to the tractor.",
            "failure": "He refuses, and you must fill the silence.",
            "critical_failure": "He drives away mid-introduction with your coat on the trailer.",
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Rehearse alone and then decide",
            "description": "Protect the legend.",
            "critical_success": "You practise on a long walk and find a voice you never knew you had.",
            "success": "A pleasant week of humming.",
            "mild_success": "You get one verse solid.",
            "mild_failure": "You practise so long that the show has been and gone.",
            "failure": "A passer-by asks if you are hurt.",
            "critical_failure": "You lose your voice entirely the night before.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
