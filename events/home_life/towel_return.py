# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   towel_gone [home_life/towel_gone.py]: fetch on a win (in 5 to 12 days)
# --- End of story links ---

# The towel is home, and it's famous.

EVENT = {
    "id": "towel_return",
    "followup_only": True,
    "once": True,
    "after": {"event": "towel_gone", "option": "fetch", "in_days": [5, 12], "outcome": "win"},
    "title": "The Museum Would Like A Word",
    "description": "A woman from the museum has heard about the rescue. She'd like **the Good Towel** for a display called 'Things Families Will Not Use'.",
    "options": [
        {
            "label": "Lend it",
            "description": "For people in the future.",
            "critical_success": "It's the hit of the season, and you get a share of the tea towel sales.",
            "success": "It looks fine behind glass.",
            "mild_success": "It's next to a gravy jug.",
            "mild_failure": "They've hung it upside down.",
            "failure": "A child dries their hands on it.",
            "critical_failure": "It's lost in the museum cupboards, for ever.",
            "money_gained": {"critical_success": "+L", "success": "+XS"},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Use it, at last",
            "description": "Today, after a bath.",
            "critical_success": "It's the best moment of your adult life. You feel you could do anything.",
            "success": "It's very good.",
            "mild_success": "It's quite good.",
            "mild_failure": "It drops fluff everywhere.",
            "failure": "It turns out to be scratchy.",
            "critical_failure": "It comes apart in your hands.",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Put it back in the bag",
            "description": "Keep it for special days.",
            "critical_success": "You find a banknote in the bottom of the bag, left there since 1998.",
            "success": "Order is restored.",
            "mild_success": "Order is mostly restored.",
            "mild_failure": "The bow won't tie.",
            "failure": "The bag splits.",
            "critical_failure": "Moths.",
            "money_gained": {"critical_success": "+M"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
