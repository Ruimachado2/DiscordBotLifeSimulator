# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_pothole [bureaucracy/after_council_pothole.py]: get_the_street_to_back_you on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_pothole, when "get_the_street_to_back_you" went badly.

EVENT = {
    "id": "then_council_pothole",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_pothole",
        "option": "get_the_street_to_back_you",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Their Turn in the Hole",
    "description": "The **street did not back you** over your pothole repair. Now a fine new hole has opened outside one of those same neighbours, and they're on your step asking for help.",
    "options": [
        {
            "label": "Help them gladly",
            "description": "Rise above it with a flask.",
            "critical_success": "They're so ashamed and grateful that the whole street turns out, and you're toasted by name.",
            "success": "Together you get it reported and fenced off properly. Bygones.",
            "mild_success": "You help, and get a mumbled thank-you.",
            "mild_failure": "They let you do all of it.",
            "failure": "The hole gets your wellington.",
            "critical_failure": "The highways officer arrives and finds only you holding the shovel.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+2"},
                "mild_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Remind them what they said",
            "description": "Gently. Or not very.",
            "critical_success": "They hang their head, apologise properly and present you with a fine bottle of cordial.",
            "success": "They squirm and say sorry. It's most satisfying.",
            "mild_success": "They half apologise.",
            "mild_failure": "They say they don't remember it that way.",
            "failure": "The row draws a crowd that sides with them.",
            "critical_failure": "You step back to make your point, straight into the hole.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "selfish",
            "standing": {
                "mild_success": {"neighbours": "-1"},
                "mild_failure": {"neighbours": "-1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Show them the right form",
            "description": "Let officialdom do the digging.",
            "critical_success": "The council fills it in a day and writes to praise your grasp of procedure.",
            "success": "The form goes in and you go back indoors.",
            "mild_success": "It goes in, slightly crumpled.",
            "mild_failure": "It's last year's form.",
            "failure": "They blame you for the wait.",
            "critical_failure": "You've ticked 'I caused this'.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
