# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_ail_sleepless_week [ailments/after_ail_sleepless_week.py]: get_up_a_street_petition on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_ail_sleepless_week, when "get_up_a_street_petition" went badly.

EVENT = {
    "id": "then_ail_sleepless_week",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_ail_sleepless_week",
        "option": "get_up_a_street_petition",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Three O'Clock Club",
    "description": "Your **petition about the car alarm** did not quieten anything. At three this morning you step outside and find half the street already there, in dressing gowns, wide awake.",
    "options": [
        {
            "label": "Make everyone cocoa",
            "description": "If you're all up, you might as well be warm.",
            "critical_success": "The finest night of the year. By dawn you're all asleep in a heap on the pavement, alarm or no alarm.",
            "success": "Cocoa, gossip and new friends. You nod off at last.",
            "mild_success": "A nice chat, and not enough mugs.",
            "mild_failure": "The milk boils over while you're listening to the alarm.",
            "failure": "Everyone wants it made differently.",
            "critical_failure": "You trip with the tray and wake the one person who was sleeping.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Lead a night walk",
            "description": "Walk until you can't hear it.",
            "critical_success": "You reach the sea front just as the sun comes up, and sleep on a bench like royalty.",
            "success": "Fresh air does the trick. Everyone yawns their way home happy.",
            "mild_success": "You walk far enough to lose the alarm, then have to walk back.",
            "mild_failure": "You can still hear it from the far end of town.",
            "failure": "It rains on the whole club.",
            "critical_failure": "You lead them in a circle and end up beside the car.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Knit earplugs",
            "description": "Wool, needles and desperation.",
            "critical_success": "Your earplugs are so good that people queue for pairs. Silence, at last, and a few coins.",
            "success": "Snug and effective. You sleep like a stone.",
            "mild_success": "They muffle the high notes.",
            "mild_failure": "They're more like small hats for ears.",
            "failure": "They itch horribly all night.",
            "critical_failure": "One gets stuck and you hear the alarm in one ear only, for ever.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
