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
    "description": "You **looked after the soup van** and nothing went badly wrong. The soup woman has decided you're good enough to learn her recipe, and holds out an apron and a ladle the size of your arm.",
    "options": [
        {
            "label": "Learn it properly",
            "description": "Every chop, every stir.",
            "critical_success": "Your first pot makes her cry. She gives you a share of the week's takings and says the ladle will be yours one day.",
            "success": "A very good pot. She nods for a long time.",
            "mild_success": "You can eat it, but she has some comments.",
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
            "label": "Keep it secret without hearing it",
            "key": "swear_to_keep_it_secret_unheard",
            "description": "Some knowledge is too heavy.",
            "critical_success": "She's so impressed by how wise you are that she gives you a flask that's always warm.",
            "success": "She respects that and sends you off with a free bowl.",
            "mild_success": "She tells you one ingredient anyway.",
            "mild_failure": "She thinks you don't like the soup.",
            "failure": "You put your fingers in your ears, badly, while she whispers it all.",
            "critical_failure": "You repeat a bit by accident and the queue hears.",
            "effects": {"stress": "-S", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
