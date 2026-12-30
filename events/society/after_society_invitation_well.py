# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   society_invitation [society/invitation.py]: eat_your_cereal_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows society_invitation, when "eat_your_cereal_with_it" went well.

EVENT = {
    "id": "after_society_invitation_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "society_invitation",
        "option": "eat_your_cereal_with_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Other Spoons",
    "description": "Since you ate your cereal with **the little left-handed spoon**, the other spoons in your drawer have been lying differently. Every morning they're all turned to face it.\n\nThis morning there's a teaspoon standing up.",
    "options": [
        {
            "label": "Give it its own drawer",
            "description": "A little privacy for all concerned.",
            "critical_success": "The spoons relax, and you find a polite note in the empty drawer that simply says 'Thoughtful.'",
            "success": "Peace in the cutlery. You feel you've handled it well.",
            "mild_success": "It's quieter, though the drawer rattles at breakfast.",
            "mild_failure": "The others crowd against the side nearest to it.",
            "failure": "You find it back with the rest by lunchtime, and they seem pleased with themselves.",
            "critical_failure": "Every spoon moves into the new drawer with it. You eat soup with a fork.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Study their habits",
            "description": "Draw a chart of who faces where.",
            "critical_success": "Your chart is so neat that you begin to notice things everywhere, and your mind feels sharper than it has in years.",
            "success": "You learn something, though you couldn't say what.",
            "mild_success": "You get a tidy chart of one morning's spoons.",
            "mild_failure": "They won't move while you're watching.",
            "failure": "You stay up all night, and at dawn they're all facing you.",
            "critical_failure": "You hear a faint tut from under the floor and can't sleep for days.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Invite people to see",
            "description": "Breakfast is at eight.",
            "critical_success": "The spoons perform beautifully. Your guests are astonished and bring pastries every week after.",
            "success": "A lively breakfast. Everyone wants to come again.",
            "mild_success": "One spoon shifts a bit. Your guests say they saw it.",
            "mild_failure": "Nothing moves, and you've bought all that milk.",
            "failure": "Your guests think you turned them round yourself, and leave early.",
            "critical_failure": "A guest pockets the little spoon, and the rest of the drawer pelts them on the way out.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
