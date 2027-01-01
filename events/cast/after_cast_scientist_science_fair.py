# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_scientist_science_fair [cast/scientist_science_fair.py]: stick_with_your_own_potato on a win (in 2 to 8 days)
# --- End of story links ---

# Follows cast_scientist_science_fair, when "stick_with_your_own_potato" went well.

EVENT = {
    "id": "after_cast_scientist_science_fair",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_scientist_science_fair",
        "option": "stick_with_your_own_potato",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "conditions": {"cast": {"scientist": "met"}},
    "title": "The Potato's Career",
    "description": "Your plain, honest potato battery worked at the science fair. Doctor Sprocket can't get over it, and has asked to borrow **the potato itself**, which is starting to sprout.",
    "options": [
        {
            "label": "Lend the potato",
            "description": "Against your better judgement.",
            "critical_success": "It comes back glowing gently and powers your bedside lamp for good. Doctor Sprocket pays you a rental fee.",
            "success": "It comes back unharmed with a tiny thank-you card.",
            "mild_success": "It comes back slightly cooked.",
            "mild_failure": "It comes back as mash.",
            "failure": "It comes back with legs, and they're fast.",
            "critical_failure": "It comes back as the whole street's power supply, briefly, then doesn't.",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Plant it",
            "description": "It's earned a quiet life.",
            "critical_success": "You get a bumper crop, and every one of them lights a torch. The greengrocer pays handsomely.",
            "success": "A fine potato plant. You feel like a proud parent.",
            "mild_success": "Three small potatoes, perfectly ordinary.",
            "mild_failure": "Something digs it up.",
            "failure": "It grows sideways into next door.",
            "critical_failure": "The crop fizzes whenever it rains and nobody will go near the bed.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Write it up",
            "description": "How one calm potato did it.",
            "critical_success": "Your teacher reads it to the whole school and it wins a county science prize, with a real cheque attached.",
            "success": "Good marks, and you understand electricity at last.",
            "mild_success": "It's short, but correct.",
            "mild_failure": "You spell 'battery' three ways.",
            "failure": "Doctor Sprocket adds a chapter and you're asked to explain the explosions.",
            "critical_failure": "You're accused of copying from the potato.",
            "critical_success_effects": {"money": 200},
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
