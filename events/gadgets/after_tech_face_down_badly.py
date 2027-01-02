# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_face_down [gadgets/face_down.py]: leave_it_where_it_is on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows tech_face_down, when "leave_it_where_it_is" went badly.

EVENT = {
    "id": "after_tech_face_down_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_face_down",
        "option": "leave_it_where_it_is",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Hold This Carefully",
    "description": "Ever since leaving your phone on the pavement cost you dearly in nerves, you've been jumpy about dropping things. So naturally someone has asked you to **carry a three-tier cake across the park**.",
    "options": [
        {
            "label": "Carry it yourself",
            "description": "Slow steps and no sudden thoughts.",
            "critical_success": "Not a crumb out of place. You're given the top tier to take home and your nerves are cured.",
            "success": "It arrives whole and you're very proud.",
            "mild_success": "It arrives with a slight lean.",
            "mild_failure": "You wipe out one side on a bush.",
            "failure": "The top tier starts to slide off and gets away.",
            "critical_failure": "It goes down, you go after it, and you pay for another cake.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Borrow a barrow",
            "description": "Let wheels take the risk.",
            "critical_success": "The barrow glides like a swan and people applaud as you pass.",
            "success": "Smooth and safe.",
            "mild_success": "A bumpy path, but it holds.",
            "mild_failure": "The wheel squeaks and you keep stopping.",
            "failure": "A kerb takes one tier.",
            "critical_failure": "The barrow runs off down the hill with the cake, without you.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Admit you drop things",
            "key": "own_up_to_butterfingers",
            "description": "Say you're not the one for this.",
            "critical_success": "Your honesty saves the cake, and you're given an easy job tasting the spare.",
            "success": "Someone steadier takes it. Everyone's relieved.",
            "mild_success": "They look let down but understand.",
            "mild_failure": "They say you'll be fine and hand it over anyway.",
            "failure": "You drop it during the handover.",
            "critical_failure": "You're put on candles instead and light all ninety-three at once. Your eyebrows go, then your jumper, then you. Everyone sings, thinking it's part of the party.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "deadly": "Set themselves alight while on candle duty",
        },
    ],
}
