# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   depression_houseplant [depression/houseplant.py]: any option except let_it_be on a win (in 8 to 25 days)
# --- End of story links ---

# Spider Plant Babies
# The droopy houseplant you looked after comes through.

EVENT = {
    "id": "depression_spider_plant_babies",
    "once": True,
    "after": [
        {
            "event": "depression_houseplant",
            "option": "give_it_a_drink",
            "outcome": "win",
            "in_days": [8, 25],
        },
        {
            "event": "depression_houseplant",
            "option": "repot_it_properly",
            "outcome": "win",
            "in_days": [8, 25],
        },
        {
            "event": "depression_houseplant",
            "option": "take_a_cutting_to_a_friend",
            "outcome": "win",
            "in_days": [8, 25],
        },
    ],
    "title": "It Had Babies",
    "description": "The spider plant, the one that was nearly done for, has thrown out long arms with little plants on the ends. Seven of them.\n\nYou did that. A glass of water and a bit of noticing, and now there are seven.",
    "options": [
        {
            "label": "Pot them all up",
            "description": "A windowsill nursery.",
            "critical_success": "Seven jam jars in a row, all thriving. You catch yourself looking forward to the morning to check on them.",
            "success": "Soil under your nails, sun on the sill and a quiet hour well spent.",
            "mild_success": "You pot four before your back says enough. Four is plenty.",
            "mild_failure": "You run out of soil and pots, and three wait in a mug.",
            "failure": "You knock the lot onto the carpet, and it's harder to take than it ought to be.",
            "critical_failure": "The big one falls with them. You sit on the floor in the soil for a while.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "sets": {"gloom": "-3"},
        },
        {
            "label": "Give them away",
            "conduct": "kind",
            "description": "One each for the street.",
            "critical_success": "By the weekend there are spider plants in windows all down the road, and people wave when they see you.",
            "success": "Seven doorsteps, seven thank-yous and two cups of tea.",
            "mild_success": "A few neighbours take one, politely.",
            "mild_failure": "Nobody's in. You walk home with all seven.",
            "failure": "One is handed straight back: 'I kill things.'",
            "critical_failure": "A goose takes the lot and gives no explanation.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {"gloom": "-3", "rep": {"neighbours": "+1"}},
        },
        {
            "label": "Just look at them for a while",
            "description": "That counts.",
            "critical_success": "You sit with a cup of tea and feel, for the first time in ages, plainly pleased with something.",
            "success": "A few minutes of green and quiet. It helps.",
            "mild_success": "Nice enough. The kettle goes cold.",
            "mild_failure": "You start counting the leaves that have gone brown.",
            "failure": "They seem to want something from you, and today you haven't got it.",
            "critical_failure": "You draw the curtain on them, then feel bad about the light.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
            "sets": {"gloom": "-1"},
        },
    ],
}
