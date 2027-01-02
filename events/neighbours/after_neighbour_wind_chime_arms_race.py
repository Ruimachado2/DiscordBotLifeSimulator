# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_wind_chime_arms_race [neighbours/wind_chime_arms_race.py]: stay_neutral_and_hang_a_spoon on a win (in 2 to 8 days)
# May book:
#   then_neighbour_wind_chime_arms_race [neighbours/then_neighbour_wind_chime_arms_race.py]: go_and_mediate_in_person on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_wind_chime_arms_race, when "stay_neutral_and_hang_a_spoon" went well.

EVENT = {
    "id": "after_neighbour_wind_chime_arms_race",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_wind_chime_arms_race",
        "option": "stay_neutral_and_hang_a_spoon",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Spoon Ambassador",
    "description": "Your simple **spoon wind chime** tinks gently on the porch. A man from the next street has walked over to hear it. His road is having a big fight about garden fountains.",
    "options": [
        {
            "label": "Lend them the spoon",
            "description": "Peace must travel.",
            "critical_success": "The fountains fall silent, the spoon comes home polished and they send a hamper with it.",
            "success": "It does its work and returns in a week.",
            "mild_success": "It works, and comes back slightly bent.",
            "mild_failure": "They argue over who gets to hang it.",
            "failure": "It does not come back.",
            "critical_failure": "Both sides bring it back and argue on your porch.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Sell him a spoon of his own",
            "description": "You have a drawer full.",
            "critical_success": "He pays handsomely and orders six more for his friends.",
            "success": "A fair price for a fine spoon.",
            "mild_success": "He argues about the price, but buys it.",
            "mild_failure": "He wants to know why it's only a spoon.",
            "failure": "He complains, at length, that it fails to tink.",
            "critical_failure": "It turns out you sold your best silver spoon for almost nothing.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Go and mediate in person",
            "description": "Follow your spoon.",
            "critical_success": "You settle the fountain war over one pot of tea and are cheered all the way home.",
            "success": "Both sides agree to switch off at dusk.",
            "mild_success": "One fountain goes off. It's a start.",
            "mild_failure": "You talk for hours over the sound of running water.",
            "failure": "You fall in a fountain.",
            "critical_failure": "Both sides agree on one thing: it is your fault.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
