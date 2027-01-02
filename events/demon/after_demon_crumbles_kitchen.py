# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_crumbles_kitchen [demon/crumbles_kitchen.py]: negotiate_a_rota on a win (in 2 to 8 days)
# --- End of story links ---

# Follows demon_crumbles_kitchen, when "negotiate_a_rota" went well.

EVENT = {
    "id": "after_demon_crumbles_kitchen",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "demon_crumbles_kitchen",
        "option": "negotiate_a_rota",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["demon_haunting", "pet_toaster"]},
    "title": "The Rota Has an Anniversary",
    "description": "You got **Pib and Crumbles to agree a rota** in the kitchen, something historians thought impossible. This morning you find the rota still on the fridge, with a new line at the bottom in red crayon: PARTY. TODAY.",
    "options": [
        {
            "label": "Throw the party",
            "description": "Toast will be served.",
            "critical_success": "It's the best kitchen party anyone has thrown: toast in shapes you didn't know existed.",
            "success": "A cheerful little party, with crumpets and no fires.",
            "mild_success": "A modest party, mostly buttering. Nobody argues.",
            "mild_failure": "The toast all comes out at once and you're buried in it.",
            "failure": "A dispute about marmalade ends the party early.",
            "critical_failure": "The streamers catch fire in the toaster, and your kitchen needs repainting.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Add your own name",
            "description": "You'd like a slot too.",
            "critical_success": "You're given Sunday mornings, breakfast in bed included.",
            "success": "You get a fair slot and a warm slice on time.",
            "mild_success": "You get Tuesdays between three and ten past.",
            "mild_failure": "Your name is added, then crossed out in crayon.",
            "failure": "You're put down for crumbs, permanently.",
            "critical_failure": "The rota now says you sleep in the hall on Fridays.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Frame it",
            "description": "History should be preserved.",
            "critical_success": "A visitor from the local paper photographs it, and pays for the picture.",
            "success": "It looks splendid in a frame, and the kitchen feels calmer.",
            "mild_success": "It's a bit wonky, but everyone's pleased.",
            "mild_failure": "The frame hides the bottom line and somebody misses their turn.",
            "failure": "The glass cracks in a way that looks like a toast rack.",
            "critical_failure": "Taking down the rota breaks the agreement, and breakfast becomes a war.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
