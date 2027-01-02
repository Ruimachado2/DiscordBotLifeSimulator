# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gym_chads_posing_lesson [gym_chads/posing_lesson.py]: let_them_oil_you_up on a win (in 2 to 8 days)
# --- End of story links ---

# Follows gym_chads_posing_lesson, when "let_them_oil_you_up" went well.

EVENT = {
    "id": "after_gym_chads_posing_lesson",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["item_gym"],
    },
    "after": {
        "event": "gym_chads_posing_lesson",
        "option": "let_them_oil_you_up",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Mister or Miss March",
    "description": "You were brilliant at that posing lesson, and somebody took notes. The Gym Chads are making a charity calendar and they want you to be **March**.",
    "options": [
        {
            "label": "Pose with pride",
            "description": "Front double biceps and a smile",
            "critical_success": "March is the page nobody turns over. The calendar sells out and a shop pays you to appear.",
            "success": "A splendid picture. You're stopped in the street.",
            "mild_success": "A good picture, though you're blinking.",
            "mild_failure": "You hold the pose so long that you get a cramp and get stuck in it.",
            "failure": "The photographer catches you mid-sneeze. That's March.",
            "critical_failure": "You're printed upside down, gleaming, on every kitchen wall in town.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {
                "critical_success": {"gym_chads": "+2"},
                "success": {"gym_chads": "+1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
        {
            "label": "Ask to hold a kitten",
            "description": "Soften the look",
            "critical_success": "The picture is so tender that vets hang it in their waiting rooms.",
            "success": "A sweet shot. Desmond buys three calendars.",
            "mild_success": "The kitten steals the page, but you're in it.",
            "mild_failure": "The kitten climbs you like a curtain.",
            "failure": "The oil and the kitten do not get along. You are scratched.",
            "critical_failure": "The kitten escapes into the roof and the photos are cancelled.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Offer to take the photos",
            "description": "Behind the camera is safer",
            "critical_success": "You're really good at this. Every chad looks like a gentle hero and they pay you properly.",
            "success": "Good photos, happy models.",
            "mild_success": "Eleven months are fine. June is mostly your thumb.",
            "mild_failure": "They make you do March anyway, in the gaps.",
            "failure": "The lens steams up in all that oil.",
            "critical_failure": "You step back for a wide shot and take the backdrop, the stage and the camera with you.",
            "effects": {"intelligence": "+S", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
