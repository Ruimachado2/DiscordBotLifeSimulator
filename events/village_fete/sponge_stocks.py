# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_chair_dries_out [village_fete/chair_dries_out.py]: suggest_the_chair_goes_in on a win (in 3 to 8 days)
# --- End of story links ---

# Into the Stocks

EVENT = {
    "id": "fete_sponge_stocks",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Into the Stocks",
    "description": "The volunteer for the wet sponge stocks has failed to appear. The committee chair is holding the hinged board open and smiling at you.",
    "options": [
        {
            "label": "Step in bravely",
            "description": "It's for the church roof.",
            "critical_success": "You heckle so magnificently that people queue for an hour. The roof is saved in one afternoon, and they give you a cut.",
            "success": "Soaked, laughing and a local hero.",
            "mild_success": "You're wet through, but someone brings you tea with a straw.",
            "mild_failure": "It's colder than you thought and there's a child with a very good arm.",
            "failure": "Somebody has left the sponges in the duck pond overnight.",
            "critical_failure": "The latch jams. The fête packs up around you and the fire brigade comes after dark.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"happiness": 1},
            "sets": {"flags": ["mood_soggy"], "rep": {"neighbours": "+1"}},
            "failure_sets": {"flags": ["mood_soggy"]},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_bin_tribunal",
                                "option": "plead_not_guilty",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "success": "Your bins did a week in the stocks, so you know the etiquette. Soaked, dignified and a local hero.",
                    "failure": "Your bins never complained about the stocks. You do, loudly, because the sponges have been in the duck pond.",
                }
            ],
        },
        {
            "label": "Sell the sponges instead",
            "description": "Manage the business end.",
            "critical_success": "You invent a three-for-two offer and raise a record sum. You're handed a commission and a sash.",
            "success": "Brisk trade. Someone else gets wet, which is how you like it.",
            "mild_success": "Decent trade, though you get splashed counting change.",
            "mild_failure": "You give the wrong change all afternoon and make it up from your own pocket.",
            "failure": "The crowd decides to practise on the salesperson.",
            "critical_failure": "The money tin goes missing, and the committee's eyes all turn the same way.",
            "effects": {"social": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Suggest the chair goes in",
            "description": "Lead from the front, Margaret.",
            "critical_success": "The whole village takes up the chant. The chair goes in, loves it, and names you as successor to nothing in particular.",
            "success": "She goes in. The queue triples.",
            "mild_success": "She agrees to ten minutes, provided you hold her glasses and take one sponge yourself.",
            "mild_failure": "She pretends to be deaf and closes the board on your wrist.",
            "failure": "The chant doesn't catch on. It's only you, chanting.",
            "critical_failure": "You're removed from the fête newsletter, the committee and the Christmas card list.",
            "effects": {"happiness": "+S"},
            "checks": {"social": 1, "stress": -1},
            "conditions": {"personality": {"daring": {"min": 1}}},
        },
        {
            "label": "Fake a cold",
            "conduct": "shifty",
            "description": "Sniff convincingly.",
            "critical_success": "Your performance is so moving that you're sent home with soup and a fruit cake.",
            "success": "They believe you and find another victim.",
            "mild_success": "They believe you, but make you hold the towels.",
            "mild_failure": "You sneeze on cue, and then cannot stop.",
            "failure": "The chair was a nurse for thirty years.",
            "critical_failure": "You're caught doing cartwheels on the lawn ten minutes later.",
            "effects": {"stress": "-S"},
            "checks": {"intelligence": 1},
            "difficulty": "easy",
        },
    ],
}
