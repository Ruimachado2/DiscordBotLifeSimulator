# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_haunted_satnav [supernatural/haunted_satnav.py]: teach_him_modern_roads on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_haunted_satnav, when "teach_him_modern_roads" went badly.

EVENT = {
    "id": "after_super_haunted_satnav_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_haunted_satnav",
        "option": "teach_him_modern_roads",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Mr Pembleton's Lesson",
    "description": "Your lesson on modern roads did not go as planned, and Mr Pembleton has decided the fault lies with the teacher. **It's his turn now.**\n\n'Today,' says the sat nav, 'we shall learn the town as it ought to be. Kindly walk to the glue works.'",
    "options": [
        {
            "label": "Be a good pupil",
            "description": "Walk the 1874 tour.",
            "critical_success": "He's so thrilled that he leads you to a spot where somebody once dropped a purse, and it's still there under a stone.",
            "success": "A great walk full of odd history. You're both happier for it.",
            "mild_success": "You get there in the end, though it's a phone shop now.",
            "mild_failure": "You walk for hours to a wall.",
            "failure": "He sends you across a pond that has been a pond since 1875.",
            "critical_failure": "You're found in a stranger's back garden, asking for the pie man.",
            "effects": {"fitness": "+S", "intelligence": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Correct his history",
            "description": "Bring library books.",
            "critical_success": "You find a map that proves him right about everything. He's so touched that he agrees to use your roads.",
            "success": "A lively argument, and you both learn something.",
            "mild_success": "He admits you're right about one old road.",
            "mild_failure": "He disputes the library.",
            "failure": "You're wrong about the old leather works and will be reminded every hour.",
            "critical_failure": "He announces your errors, loudly, in a crowded shop.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Switch him off",
            "description": "Peace at last.",
            "critical_success": "The silence is glorious. When you switch him back on he's so grateful that he behaves for a month.",
            "success": "A quiet day and no cholera warnings.",
            "mild_success": "He goes off after one last remark about your boots.",
            "mild_failure": "You get lost without him.",
            "failure": "He switches himself back on at three in the morning, mid-sentence.",
            "critical_failure": "The switch comes off in your hand, and he reads out street names at full volume all week.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "health": -15},
        },
    ],
}
