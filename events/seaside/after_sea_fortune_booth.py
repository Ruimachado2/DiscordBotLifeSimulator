# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_fortune_booth [seaside/fortune_booth.py]: put_a_coin_in_anyway on a loss (in 2 to 8 days)
# May book:
#   then_sea_fortune_booth [seaside/then_sea_fortune_booth.py]: walk_past_humming_loudly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows sea_fortune_booth, when "put_a_coin_in_anyway" went badly.

EVENT = {
    "id": "after_sea_fortune_booth",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sea_fortune_booth",
        "option": "put_a_coin_in_anyway",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Out of Order",
    "description": "You fed the clockwork fortune teller a coin and **got nothing you could use**. Tonight, walking home by the pier, you hear her whirring.",
    "options": [
        {
            "label": "Go back and hear her out",
            "description": "You did pay.",
            "critical_success": "A card slides out with such fine advice that you act on it at once, and find money in an old coat.",
            "success": "The card says 'Sorry about before'. That's enough.",
            "mild_success": "The card says 'Possibly'.",
            "mild_failure": "The card is blank on both sides.",
            "failure": "She whirrs, considers you and shakes her head.",
            "critical_failure": "She asks for another coin, takes your whole handful and stops.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Mend her",
            "description": "A hairgrip and some patience.",
            "critical_success": "She purrs into life. The pier owner pays you for the repair, and she winks.",
            "success": "A tidy repair. She nods, or a spring goes.",
            "mild_success": "She works, but only sideways.",
            "mild_failure": "You have one screw left over.",
            "failure": "Her hand closes on your sleeve until morning.",
            "critical_failure": "Her head comes off, and the pier owner wants paying.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Walk past, humming loudly",
            "description": "Fortune is what you make it.",
            "critical_success": "You feel so free that you skip the length of the pier and have the best chips of your life.",
            "success": "You get home and think no more of it.",
            "mild_success": "You only look back once.",
            "mild_failure": "The whirring seems to follow you.",
            "failure": "You walk into a bollard while not looking.",
            "critical_failure": "A gull takes your chips. That seems to be your answer.",
            "effects": {"happiness": "+S", "fitness": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
