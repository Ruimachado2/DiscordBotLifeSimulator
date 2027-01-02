# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_beard_of_bees [hairdressers/beard_of_bees.py]: offer_marketing_advice on a win (in 5 to 14 days)
# --- End of story links ---

# Jars on a Stall

EVENT = {
    "id": "hair_jar_stall",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "hair_beard_of_bees",
        "option": "offer_marketing_advice",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "title": "Jars on a Stall",
    "description": "The barber's honey-and-lard balm has gone into jars. He has hired a market stall, and since you were so full of ideas, he'd like you behind it on Saturday.",
    "options": [
        {
            "label": "Sell it with style",
            "key": "sell_it_with_a_flourish",
            "description": "Shout. Demonstrate on yourself.",
            "critical_success": "Sold out by ten. A man buys the empty crate.",
            "success": "A brisk morning. The barber counts the takings twice and gives you your share.",
            "mild_success": "You shift half, mostly to people who think it's marmalade.",
            "mild_failure": "A woman spreads it on toast in front of the queue.",
            "failure": "The sun comes out and the whole stock turns to soup.",
            "critical_failure": "You demonstrate on your own head and every bee in the county arrives. They carry you off, and the barber sells out in your memory.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "deadly": "Sold honey balm to every bee in the county",
        },
        {
            "label": "Read out the ingredients honestly",
            "conduct": "honest",
            "description": "Honey. Lard. The allotment.",
            "critical_success": "Your honesty is so refreshing that they buy it for the story.",
            "success": "Slow but steady, and nobody comes back angry.",
            "mild_success": "You sell three, all to the same loyal man.",
            "mild_failure": "At the word 'lard', people start leaving the queue.",
            "failure": "At the word 'allotment' the man from the allotments wants a word.",
            "critical_failure": "The barber hears you and takes back the apron, the stall and the biscuit.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Just mind the cash tin",
            "description": "Sit. Count. Say nothing.",
            "critical_success": "Every penny accounted for, and he slips you extra for being the only person he trusts.",
            "success": "A quiet morning on a folding chair, with a tip at the end.",
            "mild_success": "You count it right on the third go.",
            "mild_failure": "You give a customer change for a note they never handed over.",
            "failure": "A goose inspects the tin and leaves with all your spare change.",
            "critical_failure": "The tin goes home with somebody else's picnic.",
            "effects": {"money": "+S"},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
