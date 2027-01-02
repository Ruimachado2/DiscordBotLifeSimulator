# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_alien_favourite_earthling [cast/alien_favourite_earthling.py]: choose_the_health_voucher on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows cast_alien_favourite_earthling, when "choose_the_health_voucher" went badly.

EVENT = {
    "id": "after_cast_alien_favourite_earthling",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_alien_favourite_earthling",
        "option": "choose_the_health_voucher",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"cast": {"alien": {"min": 3}}},
    "title": "Customer Satisfaction",
    "description": "The health voucher from Znarf did not do what was promised. Now Znarf is at the door with a clipboard and a worried face: **'Please rate your tune-up. A bad score and I lose the sash.'**",
    "options": [
        {
            "label": "Give top marks",
            "description": "A kind little lie on a small form.",
            "critical_success": "Znarf is so grateful that they quietly run the tune-up again, the right way round. You feel marvellous.",
            "success": "Znarf keeps the sash and leaves you a casserole.",
            "mild_success": "Znarf is pleased, but asks for a comment as well.",
            "mild_failure": "Top marks enrols you for another tune-up on the spot.",
            "failure": "Your lie makes the honesty alarm on the clipboard go off.",
            "critical_failure": "You're now the face of the advert, side effects and all.",
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Tell the truth",
            "description": "Gently, with examples.",
            "critical_success": "Head office is so thankful for honest feedback that it sends real compensation, and Znarf is promoted.",
            "success": "Znarf writes it all down and thanks you. It will be fixed for the next Earthling.",
            "mild_success": "Znarf takes it bravely, but keeps sniffing.",
            "mild_failure": "Znarf cries on the form and you have to fill in another.",
            "failure": "The complaint goes to a department that sends you more forms.",
            "critical_failure": "Being honest means your knees are no longer guaranteed.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask for a demonstration",
            "description": "Let Znarf try it first.",
            "critical_success": "Znarf comes out so splendid that they give you their spare sash and a bonus pod of proper healing.",
            "success": "Znarf comes out purple and admits there may be a fault. A fair result.",
            "mild_success": "Znarf says it feels fine while walking sideways.",
            "mild_failure": "The machine does nothing to them and something else to you.",
            "failure": "You're both stuck in it until teatime.",
            "critical_failure": "You come out wearing each other's itches.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
        },
    ],
}
