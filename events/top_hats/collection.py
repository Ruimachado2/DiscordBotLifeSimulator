# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hats_behaving [top_hats/behaving.py]: any option (next day)
# --- End of story links ---

# Day four: he's back for what's in them.

GONE = {"flags": ["-hat_on"]}
KEPT = {"flags": ["-hat_on", "item_top_hat"]}

EVENT = {
    "id": "hats_collection",
    "title": "Collection Day",
    "once": True,
    "followup_only": True,
    "description": "The man's back, with a big empty sack. 'Collecting!' he calls. 'Not the hats. Just what's in 'em.' All down the street, hats are hugged a little tighter.",
    "options": [
        {
            "label": "Hand yours over",
            "description": "It's only fair.",
            "conditions": {"flags": ["hat_on"]},
            "critical_success": "He empties it, beams, and pays you handsomely because it was so full of good things.",
            "success": "He shakes something into the sack that sounds like applause, and pays you for your trouble.",
            "mild_success": "He empties it and gives you a few coins.",
            "mild_failure": "He takes hat and all. You feel you've forgotten something.",
            "failure": "He takes it, shakes it, sighs at what's there and leaves you to feel small.",
            "critical_failure": "He empties it, and a bit of you goes in too. You can't remember your own phone number.",
            "critical_failure_effects": {"stress": 35},
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"intelligence": "-S", "happiness": "-S"},
            "money_gained": {"mild_success": "+XS", "success": "+S", "critical_success": "+M"},
            "sets": GONE,
            "failure_sets": GONE,
        },
        {
            "label": "Keep it, hum and all",
            "description": "It's your hat.",
            "conditions": {"flags": ["hat_on"]},
            "critical_success": "He looks you and the hat up and down. 'You two get on,' he says, and leaves it with you.",
            "success": "You hold firm. He shrugs, and the hat gives you a grateful little tip.",
            "mild_success": "You keep it. It's stopped humming and seems to be sulking.",
            "mild_failure": "He has it off you with a hooked stick.",
            "failure": "The hat goes to him of its own accord. That stings.",
            "critical_failure": "The hat goes to him, and takes your eyebrows.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": KEPT,
            "failure_sets": GONE,
        },
        {
            "label": "Lead the street to the sea",
            "description": "All together, on three.",
            "critical_success": "Every hat goes in at once and bobs away, humming. The street carries you home and collects some money for you.",
            "success": "In they go. They sail off like a fleet, and the whole street is grateful.",
            "mild_success": "Most of them go in. It's enough to put him off.",
            "mild_failure": "Three people follow you, and one only came for the walk.",
            "failure": "They won't have it. You're the one who gets wet.",
            "critical_failure": "The tide brings every hat back to your doorstep, and he charges you for the wet ones.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"social": "-S", "health": -15},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"success": {"neighbours": "+2"}, "critical_success": {"neighbours": "+2"}},
            "sets": GONE,
            "failure_sets": GONE,
        },
        {
            "label": "Ask what he wants it for",
            "description": "Somebody should.",
            "critical_success": "He tells you. It's the loveliest thing you've ever heard, and you can't remember a word of it.",
            "success": "'Winter,' he says, patting the sack, and gives you a mint sweet.",
            "mild_success": "'Stock,' he says.",
            "mild_failure": "He pretends not to hear over the humming.",
            "failure": "He gives you a long look and puts your question in the sack.",
            "critical_failure": "He answers in the language of hats. You have a headache until the weekend.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": "-S"},
            "sets": GONE,
            "failure_sets": GONE,
        },
    ],
}
