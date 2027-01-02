# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   hats_everyone [top_hats/everyone.py]: any option (next day)
# --- End of story links ---

# Day one: a man with a tower of top hats.

EVENT = {
    "id": "hats_seller",
    "title": "Hats! Lovely Tall Hats!",
    "once": True,
    "followup": {"event": "hats_everyone", "in_days": 1},
    "description": "A cheerful man is working his way down your street with a stack of top hats taller than the lamp posts.\n\n'Everyone's having one,' he says. Nobody has one yet.",
    "options": [
        {
            "label": "Buy the tallest one",
            "description": "If you're going to do it, do it properly.",
            "critical_success": "He picks it out specially. It fits as if it's been waiting for you.",
            "success": "It's magnificent. You have to duck for doorways.",
            "mild_success": "It's a bit big, but it's yours and it's tall.",
            "mild_failure": "It comes down over your ears. No refunds.",
            "failure": "It squashes your nose. He's already next door.",
            "critical_failure": "It's so tall you hit the porch and sit down hard. You've still bought it.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"flags": ["hat_on"]},
        },
        {
            "label": "Try one on and run",
            "description": "He can't run with that lot.",
            "critical_success": "You're off like a racing dog. He shouts that it suits you.",
            "success": "You make it round the corner with the hat still on.",
            "mild_success": "You get away, hat on, puffing horribly.",
            "mild_failure": "The hat catches on a branch and stays there. He collects it without comment.",
            "failure": "He catches you, hats and all, and takes it back with a sad look.",
            "critical_failure": "You run into a bollard. He takes the hat off you while you're down.",
            "conduct": "shifty",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["hat_on"]},
        },
        {
            "label": "Say no, thank you",
            "description": "You've a perfectly good head as it is.",
            "critical_success": "He admires your certainty so much that he pays you for a tip on which houses to try.",
            "success": "He tips his hat and moves on.",
            "mild_success": "He asks twice more, then moves on.",
            "mild_failure": "He leaves a leaflet, and another, and a third.",
            "failure": "He follows you to the shops, talking about hat brims.",
            "critical_failure": "He's so hurt that he stands at your gate sighing until dark.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Ask where he gets them",
            "description": "Nobody needs that many hats.",
            "critical_success": "'Where does anybody?' he says, and tells you a great deal about felt. You feel much cleverer.",
            "success": "'Here and there,' he says, and shows you the stitching. Very fine work.",
            "mild_success": "'Abroad,' he says. He doesn't say which.",
            "mild_failure": "'Hats,' he says, and nods as if that's that.",
            "failure": "He laughs for a very long time. It isn't reassuring.",
            "critical_failure": "He looks at the top of your head and writes something down.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
