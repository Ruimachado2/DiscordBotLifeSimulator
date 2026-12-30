# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_admin_witness_signature [bureaucracy/after_admin_witness_signature.py]: mind_the_van_while_she_cooks on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_admin_witness_signature, when "mind_the_van_while_she_cooks" went well.

EVENT = {
    "id": "then_admin_witness_signature",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_admin_witness_signature",
        "option": "mind_the_van_while_she_cooks",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Secret Ladle",
    "description": "You **minded the soup van** and nothing went badly amiss. The soup woman has decided you're fit to learn her recipe, and holds out an apron and a ladle the size of your arm.",
    "options": [
        {
            "label": "Learn it properly",
            "description": "Every chop, every stir.",
            "critical_success": "Your first pot makes her cry. She cuts you in on the week's takings and calls you heir to the ladle.",
            "success": "A very good pot. She nods for a long time.",
            "mild_success": "Edible, with notes.",
            "mild_failure": "You chop for two hours and are not allowed near the pan.",
            "failure": "You salt it twice.",
            "critical_failure": "The pot goes over and takes the price board with it.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Suggest an improvement",
            "description": "A little something of your own.",
            "critical_success": "Your pinch of nutmeg is a sensation. She adds it to the menu under your name.",
            "success": "She tries it and allows it, on weekdays.",
            "mild_success": "She adds half a pinch, out of kindness.",
            "mild_failure": "She says nothing for a very long time.",
            "failure": "The customers ask what happened to the soup.",
            "critical_failure": "She takes back the apron while you're still in it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Swear to keep it secret, unheard",
            "description": "Some knowledge is too heavy.",
            "critical_success": "She's so impressed by your wisdom that she gives you a flask that's always warm.",
            "success": "She respects that and sends you off with a free bowl.",
            "mild_success": "She tells you one ingredient anyway.",
            "mild_failure": "She thinks you don't like the soup.",
            "failure": "She whispers it all while your fingers are in your ears, badly.",
            "critical_failure": "You repeat a bit by accident and the queue hears.",
            "effects": {"stress": "-S", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
