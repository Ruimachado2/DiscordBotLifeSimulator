# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_christmas_lights [neighbours/after_neighbour_christmas_lights.py]: hang_one_candle_lantern on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_christmas_lights, when "hang_one_candle_lantern" went well.

EVENT = {
    "id": "then_neighbour_christmas_lights",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_christmas_lights",
        "option": "hang_one_candle_lantern",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Lantern Trail",
    "description": "Your single candle lantern made a nice impression. Now the neighbour with all the lights wants to know if you'll **help the whole street try lanterns**.",
    "options": [
        {
            "label": "Lead the lantern making",
            "description": "Jam jars at the ready",
            "critical_success": "The street glows from end to end, people come from miles and a collection tin is pressed on you in thanks.",
            "success": "A soft, lovely road. Even the show-offs are pleased.",
            "mild_success": "About half the street joins in.",
            "mild_failure": "You run out of jam jars.",
            "failure": "It's far too windy.",
            "critical_failure": "A lantern sets light to a hedge, and it's a good hedge.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Sell lanterns on the gate",
            "description": "A little home business",
            "critical_success": "They sell out in an hour, and there's a waiting list.",
            "success": "A tidy little profit.",
            "mild_success": "You sell three and give away one.",
            "mild_failure": "You've priced them below the jars.",
            "failure": "The glue won't hold.",
            "critical_failure": "One falls on a customer's shoes, and you pay for them.",
            "effects": {"intelligence": "+XS", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Keep yours the only one",
            "description": "Some things aren't shared",
            "critical_success": "Yours is a calm little spot among all the bright bulbs, and you sit by it feeling completely at peace.",
            "success": "One lantern, one quiet evening.",
            "mild_success": "It's peaceful, apart from the glare next door.",
            "mild_failure": "They put a floodlight beside it.",
            "failure": "They call you a lantern snob.",
            "critical_failure": "The neighbour 'improves' yours with a flashing reindeer, which falls on your gate.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
