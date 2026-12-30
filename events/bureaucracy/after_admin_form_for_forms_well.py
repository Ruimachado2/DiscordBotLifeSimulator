# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_form_for_forms [bureaucracy/form_for_forms.py]: forge_form_9_on_a_napkin on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_form_for_forms, when "forge_form_9_on_a_napkin" went well.

EVENT = {
    "id": "after_admin_form_for_forms_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_form_for_forms",
        "option": "forge_form_9_on_a_napkin",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Her Own Form",
    "description": "Your napkin got past the woman behind the glass. She has tracked you down, looking shy: she wants a day off, and **the form for it needs a form**.",
    "options": [
        {
            "label": "Napkin it for her",
            "description": "Same technique, fresh napkin",
            "critical_success": "Approved! She goes paddling for the first time in years and stamps everything of yours in advance.",
            "success": "It works. She sends a postcard with a very neat stamp.",
            "mild_success": "She gets half a day, and takes it standing near the door.",
            "mild_failure": "The napkin has soup on it, and soup is not a date.",
            "failure": "Her manager says one napkin is an accident and two is a plot.",
            "critical_failure": "You're both written up, on proper forms, in triplicate.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Find the loophole",
            "description": "Read the small print",
            "critical_success": "Buried on page ninety is a clause giving her a whole fortnight. She cries on the rubber stamp.",
            "success": "You find the right box. She's off on Friday.",
            "mild_success": "You find a loophole for a long lunch.",
            "mild_failure": "The loophole needs a form.",
            "failure": "You read for hours and end up approving your own retirement by mistake.",
            "critical_failure": "You discover she owes the office three days.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "standing": {"critical_success": {"council": "+1"}, "success": {"council": "+1"}},
        },
        {
            "label": "Mind the window for her",
            "description": "You've seen how it's done",
            "critical_success": "You clear a queue that's stood since autumn. The office pays you for the day.",
            "success": "A quiet shift. Nobody suspects a thing.",
            "mild_success": "You manage, by saying 'come back Monday' a lot.",
            "mild_failure": "A man wants Form 9 and you haven't the heart.",
            "failure": "You stamp your own hand repeatedly.",
            "critical_failure": "You approve a shed the size of a cathedral. Someone must pay to have it undone, and it's you.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
