# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_tree_secrets [family_chaos/tree_secrets.py]: track_down_her_hidden_pie_hoard on a win (in 5 to 12 days)
# --- End of story links ---

# Follows digging up Peg the pie thief's hoard (family_tree_secrets).

EVENT = {
    "id": "family_peg_exhibit",
    "title": "Peg's Property",
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "description": "The local museum has heard what you dug up under the old mill. A curator is at the door with a form. She says anything of Peg 'The Pie' Hargreaves belongs in the Peg Room, and that you look so like the wanted poster that it's given her a shock.",
    "after": {
        "event": "family_tree_secrets",
        "option": "track_down_her_hidden_pie_hoard",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "options": [
        {
            "label": "Donate it to the Peg Room",
            "description": "History belongs to everyone.",
            "critical_success": "They unveil a plaque with your name, and Mayor {mayor} gives you free entry and a surprisingly generous reward.",
            "success": "Your find gets its own little glass case. The family come to look and argue happily.",
            "mild_success": "It goes in a drawer 'for now'. You get a tote bag.",
            "mild_failure": "The form is eight pages long and asks for Peg's signature.",
            "failure": "The curator drops it. You both stand in silence.",
            "critical_failure": "The case is burgled on opening night, and the family are first on the list.",
            "money_gained": {"critical_success": "+M"},
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Finders keepers",
            "description": "It's what Peg would have said.",
            "critical_success": "A collector of pie crime pays you very handsomely indeed, and asks if you have any of her crumbs.",
            "success": "You keep it on the mantelpiece and feel wonderfully naughty.",
            "mild_success": "You keep it, and shut the curtains a lot.",
            "mild_failure": "The curator takes to watching from a parked car.",
            "failure": "She comes back with a court letter and you hand it over with a fee.",
            "critical_failure": "You're on a new wanted poster next to Peg's. It's the same picture.",
            "critical_success_effects": {"money": 300},
            "effects": {"money": "+M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Bake a pie in her honour and offer that",
            "description": "A replica of her finest hour.",
            "critical_success": "The curator eats it on the doorstep, weeps and tears up the form. She books you for every museum open day.",
            "success": "She takes the pie for the Peg Room and lets you keep the rest.",
            "mild_success": "She takes the pie and still wants the form.",
            "mild_failure": "The pie sags on the way to the door.",
            "failure": "The pie vanishes before she can have it. Nobody believes it wasn't you.",
            "critical_failure": "The pie sets the oven alight. Peg never had this problem; she didn't bake.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
