# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_pogo_commute [daredevils/after_dare_pogo_commute.py]: lead_the_bounce_to_town on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_pogo_commute, when "lead_the_bounce_to_town" went badly.

EVENT = {
    "id": "then_dare_pogo_commute",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_pogo_commute",
        "option": "lead_the_bounce_to_town",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "How to Stop",
    "description": "Your **pogo procession to town** ended in a muddle. Your followers are still keen, but one thing is now clear: none of them knows how to stop.",
    "options": [
        {
            "label": "Hold a stopping lesson",
            "description": "On the grass. Far from anything.",
            "critical_success": "By noon they all stop at the same time. It's so elegant that the town asks for a show and collects money in a bucket.",
            "success": "Everyone learns to stop. What a relief.",
            "mild_success": "Most can stop, given a long run-up.",
            "mild_failure": "They stop by grabbing you.",
            "failure": "One sails off over the hedge.",
            "critical_failure": "You demonstrate and don't stop.",
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Pad everything",
            "description": "Cushions for all.",
            "critical_success": "Dressed as walking sofas they bounce safely all day, and become the pride of the town.",
            "success": "Plenty of bumps, no harm done.",
            "mild_success": "They look silly and feel fine.",
            "mild_failure": "They can't fit through the gate.",
            "failure": "It's a hot day and someone faints into you.",
            "critical_failure": "The cushions you borrowed come back in shreds.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Disband the followers",
            "description": "Every bounce must end.",
            "critical_success": "They bow, hang up their bells and give you one as a keepsake. Peaceful mornings return.",
            "success": "They drift away without fuss.",
            "mild_success": "All but one give up.",
            "mild_failure": "They ring outside to make you reconsider.",
            "failure": "They can't stop long enough to hear you.",
            "critical_failure": "One bounces into your fence to make the point.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
