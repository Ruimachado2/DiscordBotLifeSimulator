# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fete_tug_anchor [village_fete/after_fete_tug_anchor.py]: sit_down_to_pies_with_them on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_fete_tug_anchor, when "sit_down_to_pies_with_them" went well.

EVENT = {
    "id": "then_fete_tug_anchor",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fete_tug_anchor",
        "option": "sit_down_to_pies_with_them",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Your Turn to Host",
    "description": "**The pie peace with the next village has held.** So well, in fact, that they're coming over for a return supper, and both sides agree there's only one person who could possibly host it.",
    "options": [
        {
            "label": "Cook for both villages",
            "description": "A very large dish",
            "critical_success": "It's a feast they'll talk about for years, and the hat goes round handsomely for the cook.",
            "success": "Hot pies, full tables, no ropes.",
            "mild_success": "There's just about enough.",
            "mild_failure": "Their side asks who made the pastry, not nicely.",
            "failure": "The oven gives up halfway.",
            "critical_failure": "The pie dish breaks, the gravy takes the table and the treaty wobbles.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask everyone to bring one",
            "description": "You supply the plates",
            "critical_success": "Forty pies arrive, you keep the leftovers and feel like royalty for a week.",
            "success": "A splendid spread at little effort.",
            "mild_success": "They all bring the same one.",
            "mild_failure": "Nobody brings the plates back.",
            "failure": "Both villages bring only gravy.",
            "critical_failure": "A row over crusts ends with your fence being used in a pull.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Organise friendly games",
            "description": "No ropes allowed",
            "critical_success": "The egg and spoon unites them for ever, and you're named peacemaker on a tiny cup.",
            "success": "Good fun, no grudges.",
            "mild_success": "It's friendly until the sack race.",
            "mild_failure": "Someone suggests a tug.",
            "failure": "You referee and both sides disagree.",
            "critical_failure": "It turns into a tug of war with a tablecloth.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
