# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_council_fast_track [factions/council_fast_track.py]: ask_about_that_old_fine on a win (in 2 to 8 days)
# --- End of story links ---

# Follows faction_council_fast_track, when "ask_about_that_old_fine" went well.

EVENT = {
    "id": "after_faction_council_fast_track",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_council_fast_track",
        "option": "ask_about_that_old_fine",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Please Explain Your Method",
    "description": "You asked about your **old fine** and, against all known science, it got smaller. A junior clerk has written. Nobody in the department has seen that happen, and he wants to know how you did it.",
    "options": [
        {
            "label": "Teach him your method",
            "description": "Bring biscuits.",
            "critical_success": "He's so grateful that the council pays you a fee for your advice, with three copies of the paperwork.",
            "success": "He takes careful notes and the whole office smiles at you now.",
            "mild_success": "He understands the main idea, and you get a lukewarm tea.",
            "mild_failure": "He writes it down as a complaint.",
            "failure": "His manager overhears and reviews your case again.",
            "critical_failure": "You demonstrate on a live file and are fined for handling it.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "mild_success": {"council": "+1"},
            },
        },
        {
            "label": "Sell him the secret",
            "description": "Knowledge has a price.",
            "critical_success": "He pays from the tea fund without blinking. It was just politeness, but never mind.",
            "success": "A few coins for a little wisdom.",
            "mild_success": "He offers a book of lunch coupons.",
            "mild_failure": "He asks for a receipt you can't provide.",
            "failure": "He reports you for trading without a licence.",
            "critical_failure": "You're fined for it, and this one stays the same size.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S", "success": "+XS", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-1"}},
        },
        {
            "label": "Say it was luck",
            "description": "Some things can't be taught.",
            "critical_success": "He's so charmed by your modesty that he loses another old form of yours in the shredder, happily.",
            "success": "He thanks you and goes back to his stamps.",
            "mild_success": "He believes you, mostly.",
            "mild_failure": "He keeps writing to check.",
            "failure": "He calls you in to be lucky in person, all morning.",
            "critical_failure": "He decides luck is irregular and opens an inquiry.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
