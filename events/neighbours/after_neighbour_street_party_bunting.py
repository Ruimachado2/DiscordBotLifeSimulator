# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_street_party_bunting [neighbours/street_party_bunting.py]: suggest_a_compromise on a win (in 2 to 8 days)
# May book:
#   then_neighbour_street_party_bunting [neighbours/then_neighbour_street_party_bunting.py]: judge_them_honestly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_street_party_bunting, when "suggest_a_compromise" went well.

EVENT = {
    "id": "after_neighbour_street_party_bunting",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_street_party_bunting",
        "option": "suggest_a_compromise",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Diplomat of the Street",
    "description": "Your **mixed bunting compromise** really did get hung up. Now the two bunting neighbours are back with two very different trifles, and each wants theirs to be the official one.",
    "options": [
        {
            "label": "Invent a two-layer trifle",
            "description": "Compromise worked once.",
            "critical_success": "It is magnificent. Both cooks claim it, hug each other and send you home with the leftovers and a tip for your trouble.",
            "success": "Half of each. Everyone has seconds.",
            "mild_success": "It slumps, but tastes fine.",
            "mild_failure": "The layers mix into one sad brown mess.",
            "failure": "Both cooks are appalled together.",
            "critical_failure": "You drop the lot on a very nice rug and pay to have it cleaned.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Judge them honestly",
            "description": "One spoon each. Then the truth.",
            "critical_success": "Your verdict is so kind and fair that they both go away delighted.",
            "success": "You choose a winner and nobody is upset.",
            "mild_success": "You pick one and the other person sniffs, a bit offended.",
            "mild_failure": "You ask for a second taste and they see through it.",
            "failure": "The one who lost doesn't speak to you all afternoon.",
            "critical_failure": "One was a shepherd's pie. You praised it as a trifle.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Declare yourself full",
            "description": "No trifle for you.",
            "critical_success": "They admire your restraint and settle it between themselves, then bring you a doggy bag of each.",
            "success": "They wander off to find another judge.",
            "mild_success": "They leave one on your wall, to make a point.",
            "mild_failure": "They wait until you're hungry again.",
            "failure": "Your stomach rumbles loudly while you're making your excuse.",
            "critical_failure": "They both feed you anyway, and you cannot move for hours.",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
