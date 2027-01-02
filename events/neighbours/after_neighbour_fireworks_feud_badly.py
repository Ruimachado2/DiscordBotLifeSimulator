# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_fireworks_feud [neighbours/fireworks_feud.py]: join_the_party on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_fireworks_feud, when "join_the_party" went badly.

EVENT = {
    "id": "after_neighbour_fireworks_feud_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_fireworks_feud",
        "option": "join_the_party",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "What the Tortoise Wants",
    "description": "You **went to the tortoise's party** and the tortoise, the guest of honour, was not pleased with you. A letter has arrived: its family says the tortoise wants you to make it up to him.",
    "options": [
        {
            "label": "Bring a lettuce",
            "description": "The finest you can find",
            "critical_success": "The tortoise eats it from your hand, slowly, for an hour. You are wholly forgiven and much admired.",
            "success": "A good lettuce, a calm nibble and peace restored.",
            "mild_success": "It accepts the outer leaves only.",
            "mild_failure": "The lettuce is limp and so is the reception.",
            "failure": "You bring a cabbage. There are words.",
            "critical_failure": "The tortoise bites your finger and will not let go. You're still wearing him at the hospital.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "conduct": "kind",
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
            "standing": {"critical_success": {"neighbours": "+1"}},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Offer to tortoise-sit",
            "description": "Spend an afternoon looking after him",
            "critical_success": "The two of you doze in the sun and become firm friends. The family presses payment on you.",
            "success": "A peaceful afternoon. Your reputation recovers nicely.",
            "mild_success": "It goes well apart from one brief escape to the path.",
            "mild_failure": "It hides in its shell until you leave.",
            "failure": "You lose it for two hours. It was under the sofa.",
            "critical_failure": "It gets out, is found three gardens away and you're blamed loudly.",
            "effects": {"health": "+XS", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Deny everything",
            "description": "There were many people there",
            "critical_success": "The only witness is the tortoise, who can't testify. You're cleared and toasted.",
            "success": "They let it drop with a shrug.",
            "mild_success": "They accept it, but the tortoise turns round as you pass.",
            "mild_failure": "Someone has a photograph.",
            "failure": "There are several photographs and a slideshow.",
            "critical_failure": "They've laminated the evidence and posted one to every house.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -30},
        },
    ],
}
