# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_spare_bin_lids [neighbours/spare_bin_lids.py]: run_a_street_lid_amnesty on a win (in 2 to 8 days)
# May book:
#   then_neighbour_spare_bin_lids [neighbours/then_neighbour_spare_bin_lids.py]: nominate_someone_else on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_spare_bin_lids, when "run_a_street_lid_amnesty" went well.

EVENT = {
    "id": "after_neighbour_spare_bin_lids",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_spare_bin_lids",
        "option": "run_a_street_lid_amnesty",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Lid Warden",
    "description": "Your **street lid amnesty** got lids back to their owners, and people noticed. A man in a dressing gown has a letter signed by lots of neighbours. They want you to be in charge of the bins.",
    "options": [
        {
            "label": "Accept the job",
            "key": "accept_the_post",
            "description": "Power. Responsibility. Lids.",
            "critical_success": "Bin day goes perfectly, and everyone on the street gives some money to thank you.",
            "success": "A tidy first week. People admire you a lot.",
            "mild_success": "You manage it, apart from the recycling.",
            "mild_failure": "You are woken at six about a food caddy.",
            "failure": "You announce the wrong bin day.",
            "critical_failure": "Every bin on the street is left out wrong, and they know exactly who to blame.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Paint numbers on every lid",
            "description": "Solve it for ever with a brush.",
            "critical_success": "Your numbers are so handsome that a sign shop asks who did them, and pays you for more.",
            "success": "Every lid numbered. A lasting triumph.",
            "mild_success": "You paint most of the numbers, one upside down.",
            "mild_failure": "You run out of paint at number 8.",
            "failure": "You paint 6 on number 9 and start it all again.",
            "critical_failure": "You knock the tin over a parked car.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Nominate someone else",
            "description": "Point firmly at the dressing gown.",
            "critical_success": "He is thrilled, weeps a little and brings you pastries in gratitude.",
            "success": "He accepts, and you are free.",
            "mild_success": "He takes the job, but often asks you for advice.",
            "mild_failure": "He nominates you back.",
            "failure": "They take a vote and you lose it, which means you win the job.",
            "critical_failure": "He is a tyrant by Friday, and everyone says it was your idea.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
