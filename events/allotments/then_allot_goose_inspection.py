# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_allot_goose_inspection [allotments/after_allot_goose_inspection.py]: attend_with_your_finest_veg on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_allot_goose_inspection, when "attend_with_your_finest_veg" went well.

EVENT = {
    "id": "then_allot_goose_inspection",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_allot_goose_inspection",
        "option": "attend_with_your_finest_veg",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Guest of the Panel",
    "description": "The geese **accepted your vegetables** at your hearing, and they remember a good grower. An official letter, written neatly in mud, asks you to sit on the panel and judge somebody else's cabbage.",
    "options": [
        {
            "label": "Judge it strictly",
            "description": "A cabbage is a serious matter.",
            "critical_success": "Your ruling is so severe and so fair that the chamber honks for a full minute.",
            "success": "You find a slug hole and the panel nods gravely.",
            "mild_success": "A sound verdict, though you're asked to speak up.",
            "mild_failure": "You praise a lettuce by mistake.",
            "failure": "You're overruled by the whole bench.",
            "critical_failure": "You sit on the cabbage.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Plead for the accused",
            "description": "You've stood where they're standing.",
            "critical_success": "You argue so well that the cabbage is pardoned and its grower brings you a great basket of veg.",
            "success": "Mercy is granted. The grower is very grateful.",
            "mild_success": "The punishment is cut in half, to one basket.",
            "mild_failure": "The panel asks whose side you're on.",
            "failure": "Your speech is drowned by honking.",
            "critical_failure": "The accused changes their plea and blames you.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Say you can't come",
            "key": "send_your_excuses",
            "description": "One official letter was enough.",
            "critical_success": "They accept so graciously that they send a fine feather for your hat.",
            "success": "A honk at the gate and that's the end of it.",
            "mild_success": "They accept, and pencil you in for next time.",
            "mild_failure": "They want your excuse in mud.",
            "failure": "They hold the hearing outside your window.",
            "critical_failure": "They send the colonel to ask if you're unwell, repeatedly.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
