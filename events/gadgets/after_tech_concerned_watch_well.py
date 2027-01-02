# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_concerned_watch [gadgets/concerned_watch.py]: take_it_off on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_concerned_watch, when "take_it_off" went well.

EVENT = {
    "id": "after_tech_concerned_watch_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_concerned_watch",
        "option": "take_it_off",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "We're Sorry You Left",
    "description": "You took off the worried watch and got some peace. Its makers have now sent a long, hurt survey titled **'Why did you take us off?'**, with a prize draw for those who answer.",
    "options": [
        {
            "label": "Answer honestly",
            "description": "Every word of it.",
            "critical_success": "Your answers are so useful that they remove the PE teacher voice for everyone and send you a handsome prize.",
            "success": "They thank you and send a voucher.",
            "mild_success": "They send a sticker.",
            "mild_failure": "They argue with question three.",
            "failure": "They offer to send a second watch.",
            "critical_failure": "They sign you up for daily encouragement by phone call.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Exercise, just to show them",
            "description": "No gadget required.",
            "critical_success": "You feel so good that you write 'I don't need you' on the survey in big letters.",
            "success": "A lovely jog, unrecorded.",
            "mild_success": "A short stroll counts.",
            "mild_failure": "You wonder how many steps that was.",
            "failure": "You pull a muscle in your leg with nobody to warn you.",
            "critical_failure": "You run into a hedge while looking at your bare wrist.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Send back a blank form",
            "description": "Say nothing with feeling.",
            "critical_success": "The silence moves them so much that they send a consolation hamper.",
            "success": "They take the hint.",
            "mild_success": "One follow-up email.",
            "mild_failure": "They send it again in bold.",
            "failure": "They ring at teatime.",
            "critical_failure": "Your blank form is taken as a yes to everything and you're charged for a year of coaching.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -180},
        },
    ],
}
