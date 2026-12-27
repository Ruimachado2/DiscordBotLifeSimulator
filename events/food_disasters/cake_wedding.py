# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_runaway_wedding_cake [food_disasters/runaway_wedding_cake.py]: let_it_go (in 8 to 16 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "food_cake_wedding",
    "after": {
        "event": "food_runaway_wedding_cake",
        "option": "let_it_go",
        "outcome": "any",
        "in_days": [8, 16],
    },
    "title": "The Cake's Getting Married",
    "description": "You let it go, and it hasn't forgotten. The **wedding cake** is on your doorstep: three tiers, a tan and a small suitcase. It's met someone. She's a quiche. It's on Saturday, by the sea, and it hasn't got any family.\n\nIt would like you to walk it up the aisle.",
    "options": [
        {
            "label": "Say you'd be honoured",
            "description": "You would be, actually.",
            "conduct": "kind",
            "critical_success": "You walk it up the aisle in the sun, and it leans on you the whole way. There isn't a dry eye or a dry sponge on the beach. It saves you the top tier.",
            "success": "It goes without a crumb out of place. They dance until the tide comes in, and you're in all the photographs.",
            "mild_success": "You drop a tier on the way up, but love's love, and icing's glue.",
            "mild_failure": "A seagull objects. There's a pause in all the right places, but it's never quite the same.",
            "failure": "You carry it over the sand, and you trip. You're there for the rest of the wedding with a spade and a little pot of jam.",
            "critical_failure": "You walk it up the aisle, and somebody's brought a knife. It's only habit. Nobody's ever told them. You're the one who has to tell the quiche.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
        },
        {
            "label": "Ask it whether it's sure",
            "description": "It ran away from the last one.",
            "conduct": "honest",
            "critical_success": "It puts down the suitcase. You talk until three in the morning. It is sure, and now it knows why. It says that nobody's ever asked it anything before, except 'how many slices?'",
            "success": "It thinks, and says yes, quietly. You believe it. You iron its ribbon.",
            "mild_success": "It isn't sure, but it's going, and that's most of what being sure is.",
            "mild_failure": "It wasn't having doubts until you asked. It's having them now, all over the hall carpet.",
            "failure": "It runs. You really should've seen it coming. The quiche would like a word.",
            "critical_failure": "It sits down on your sofa to think it over. It's there until it goes off.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Tell the couple you've found their cake",
            "description": "They did pay for it.",
            "conduct": "selfish",
            "critical_success": "They come at once, all ready to be cross, and find it holding hands with a quiche. They buy it a toaster. The friend forgives you completely.",
            "success": "They take it well. They'd gone off cake, they say. They send it their best.",
            "mild_success": "They ask you to send them the bill for the first one. You tear it up together.",
            "mild_failure": "They want it back. It hides behind you. It's a difficult ten minutes.",
            "failure": "They bring forks. The cake gives you a look you'll see for the rest of your life, and goes out by the window.",
            "critical_failure": "They bring forks, plates and all of their guests. You hear afterwards that it was delicious.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-L"},
        },
    ],
}
