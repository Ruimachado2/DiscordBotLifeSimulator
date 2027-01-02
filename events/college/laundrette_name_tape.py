# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   college_laundrette_shrinkage [college/laundrette_shrinkage.py]: buy_a_new_one_at_the_charity_shop on high failure (in 4 to 14 days)
# --- End of story links ---

# Whoever sewed that name tape wants their jumper (college_laundrette_shrinkage).

EVENT = {
    "id": "college_name_tape_owner",
    "stages": ["young_adult"],
    "once": True,
    "after": {
        "event": "college_laundrette_shrinkage",
        "option": "buy_a_new_one_at_the_charity_shop",
        "outcome": "failure",
        "in_days": [4, 14],
    },
    "title": "Do Not Resell",
    "description": "A small, fierce woman stops you outside the laundrette. She is pointing at the jumper from the charity shop.\n\n'My husband only lent that to the church jumble sale,' she says. 'Lent.' The jumper has a name label in it, and she has the other half in her purse.",
    "options": [
        {
            "label": "Hand it over there and then",
            "description": "It's freezing, but it's hers.",
            "critical_success": "She is so touched that she knits you a better one in a fortnight, with your own name in it.",
            "success": "She takes it, sniffs it and nods. You get a toffee for your trouble.",
            "mild_success": "She takes it and checks it for stains, at length.",
            "mild_failure": "She says it has stretched.",
            "failure": "You get stuck in it halfway and she has to pull.",
            "critical_failure": "She says it isn't the same now you've been in it, and demands that you wash it first.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": "-XS"},
            "difficulty": "easy",
        },
        {
            "label": "Argue that you paid for it",
            "description": "A receipt is a receipt.",
            "critical_success": "She admires your nerve, lets you keep it and invites you to Sunday dinner.",
            "success": "She agrees, as long as you wear it with respect.",
            "mild_success": "You agree to share it: you get weekdays.",
            "mild_failure": "She follows you to your lecture to keep an eye on it.",
            "failure": "The woman who runs the laundrette takes her side. You never get change there again.",
            "critical_failure": "She takes one sleeve to hold until you give the rest back.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Run for the bus",
            "description": "In the jumper.",
            "critical_success": "You make the bus, and she waves you off with real respect.",
            "success": "You make it, warm and only slightly ashamed.",
            "mild_success": "You make it, but she knows your route now.",
            "mild_failure": "The bus pulls away without you. You stand next to her in silence.",
            "failure": "She is faster than she looks.",
            "critical_failure": "She was the bus driver.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+XS"},
            "failure_effects": {"social": "-S", "stress": "+XS"},
        },
    ],
}
