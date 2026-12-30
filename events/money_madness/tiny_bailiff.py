# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_tooth_fairy_audit [money_madness/tooth_fairy_audit.py]: ignore_the_letter on a loss (in 3 to 7 days)
# --- End of story links ---

# The Tooth Fairy's bailiff is still on the windowsill after the ignored letter.

EVENT = {
    "id": "money_tiny_bailiff",
    "stages": ["young_adult", "adult"],
    "title": "The Windowsill Bailiff",
    "description": "There is a tiny bailiff from the Tooth Fairy Revenue Office on your windowsill, and he is not budging. Arms folded. Very small boots. He has started bringing sandwiches, and this morning he has brought a colleague with a tiny clipboard.",
    "after": {
        "event": "money_tooth_fairy_audit",
        "option": "ignore_the_letter",
        "outcome": "loss",
        "in_days": [3, 7],
    },
    "once": True,
    "options": [
        {
            "label": "Pay him to go away",
            "description": "With the late fee.",
            "critical_success": "He is so pleased to close a case that he refunds you for a tooth they'd forgotten to pay for.",
            "success": "You pay. He stamps a leaf, packs his sandwiches and leaves by the gutter.",
            "mild_success": "He goes, but takes a button as interest.",
            "mild_failure": "The amount has gone up by the number of sandwiches.",
            "failure": "He counts it, shakes his head and unfolds a tiny deckchair.",
            "critical_failure": "He takes the money, then distrains your good spoons as well.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "money_lost": {"critical_failure": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make him a cup of tea",
            "description": "In a thimble.",
            "critical_success": "Over tea he admits the whole case was a filing error, and tears it up in tiny pieces.",
            "success": "He has not been offered tea since 1911. The case is quietly dropped.",
            "mild_success": "He softens and gives you another month, then another.",
            "mild_failure": "He drinks the tea and carries on looming, at his height.",
            "failure": "He records the tea as an attempted bribe.",
            "critical_failure": "He records the tea as a bribe and calls for backup. There are forty on the windowsill now.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Show him your adult teeth",
            "description": "Prove you're all accounted for.",
            "critical_success": "He counts them, finds you were underpaid for one in childhood and settles up with interest.",
            "success": "He counts them twice, ticks a box and apologises for the inconvenience.",
            "mild_success": "He is not convinced, but he's frightened of your mouth and leaves.",
            "mild_failure": "He wants to check the back ones. It takes an hour.",
            "failure": "The count is one short. He makes a very long note.",
            "critical_failure": "He climbs in to check, and you sneeze. There is paperwork about it.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "money": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
