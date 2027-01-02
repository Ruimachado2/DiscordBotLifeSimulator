# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   town_wilf_diving [townsfolk/wilf_brave.py]: any option (in 10 to 25 days)
# --- End of story links ---

# Cousin Wilf: an honorary cousin, never real family.

EVENT = {
    "id": "town_wilf_list",
    "once": True,
    "weight": 12,
    "title": "Cousin Wilf's List",
    "description": "**Cousin Wilf**, who isn't really your cousin (your mums once shared a seat on a coach), has a list of everything that could go wrong today. Number one is you going out.",
    "options": [
        {
            "label": "Take Wilf out anyway",
            "description": "Fresh air.",
            "critical_success": "Nothing on the list happens. Wilf is so overjoyed that lunch is on Wilf, and so is a present.",
            "success": "A good day. Wilf crosses off six things.",
            "mild_success": "Wilf enjoys some of it.",
            "mild_failure": "It rains, which was number four.",
            "failure": "Number nine happens.",
            "critical_failure": "Numbers two to thirty happen in order. Wilf is almost pleased.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Go through the list together",
            "description": "Item by item.",
            "critical_success": "You find a real gas leak at item 58. There's a reward from the gas people.",
            "success": "Wilf calms down, and you learn a lot about lightning.",
            "mild_success": "You get to item 40.",
            "mild_failure": "Wilf adds more.",
            "failure": "Now you're worried too.",
            "critical_failure": "You both spend the night in the bath with colanders on.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+L"},
        },
        {
            "label": "Eat the list",
            "description": "Gone.",
            "critical_success": "Wilf stares, then laughs for the first time in years and declares you the bravest person alive.",
            "success": "Wilf is too surprised to worry.",
            "mild_success": "Wilf has a copy.",
            "mild_failure": "It was laminated.",
            "failure": "It was Wilf's only copy, and Wilf goes quiet.",
            "critical_failure": "Eating paper was item one.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
