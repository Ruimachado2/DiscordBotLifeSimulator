# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_tech_one_percent [gadgets/after_tech_one_percent.py]: lend_your_charger on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_tech_one_percent, when "lend_your_charger" went well.

EVENT = {
    "id": "then_tech_one_percent",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_tech_one_percent",
        "option": "lend_your_charger",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Chain",
    "description": "Since you **lent your charger to a stranger**, word has spread. Today there's a small, polite line of people at your usual bench, each holding out a nearly dead phone.",
    "options": [
        {
            "label": "Set up a charging station",
            "description": "Extension leads for all.",
            "critical_success": "It becomes the friendliest spot in town and a café pays you to run it outside their door.",
            "success": "Everyone leaves fully charged and grateful.",
            "mild_success": "It works, with some squabbling over the fast socket.",
            "mild_failure": "There are more phones than plugs.",
            "failure": "Your lead gets tangled round a pushchair.",
            "critical_failure": "Sparks fly, the café blames you and you pay for their fuse box.",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Help just one",
            "description": "The one with the fewest per cent.",
            "critical_success": "She was about to get the call of her life, takes it, and sends you a present.",
            "success": "One saved afternoon. That'll do nicely.",
            "mild_success": "It's saved, after a debate about who was lowest.",
            "mild_failure": "The others watch you with great sorrow.",
            "failure": "You pick the one who was fibbing.",
            "critical_failure": "The line turns into a row and someone walks off with your charger.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Find a new bench",
            "description": "Kindness has its limits.",
            "critical_success": "You find a perfect bench with a sea view where nobody has a phone at all.",
            "success": "A quiet sit, unbothered.",
            "mild_success": "Quiet, until one of them spots you.",
            "mild_failure": "They follow you in single file.",
            "failure": "The new bench is wet paint.",
            "critical_failure": "They find you, and the story goes round that you're mean.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
