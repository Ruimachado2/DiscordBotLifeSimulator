# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_geese_friendly [factions/geese_friendly.py]: kneel_and_accept_the_sash on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows faction_geese_friendly, when "kneel_and_accept_the_sash" went badly.

EVENT = {
    "id": "after_faction_geese_friendly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_geese_friendly",
        "option": "kneel_and_accept_the_sash",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "A Second Attempt at Dignity",
    "description": "The goose **sash ceremony** had a mishap, and you were at the middle of it. The Assembly has discussed it at length. A card has arrived: they are prepared to do the whole thing again, if you'll rehearse.",
    "options": [
        {
            "label": "Rehearse properly",
            "description": "Kneel. Rise. Do not sneeze.",
            "critical_success": "Your second go is flawless. The geese are moved to honking tears and add a small silver bread knife.",
            "success": "A dignified ceremony with no surprises.",
            "mild_success": "You get through it, a little stiffly.",
            "mild_failure": "You rehearse so long your knees lock.",
            "failure": "You rise early again. Old habits.",
            "critical_failure": "You topple into the cushion-bearer, the second cushion and the pond.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Bring a peace offering",
            "description": "Good bread, well sliced.",
            "critical_success": "The finest loaf they've ever seen. The mishap is struck from the record.",
            "success": "They accept the bread and speak no more of it.",
            "mild_success": "They take it, though one checks the crust.",
            "mild_failure": "It's sliced bread, and there are views about that.",
            "failure": "A dog gets there first.",
            "critical_failure": "You've brought stale bread. To the Assembly.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Decline with a bow",
            "description": "Quit while you're only slightly behind.",
            "critical_success": "Your bow is so perfect that they send the sash round by post, with compliments.",
            "success": "They accept your bow and leave it there.",
            "mild_success": "They accept, though the sash-bearer looks relieved in a pointed way.",
            "mild_failure": "A goose mutters at you for a week.",
            "failure": "Your bow is judged a curtsey, and there's debate.",
            "critical_failure": "You bow into the eldest member. Again.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
