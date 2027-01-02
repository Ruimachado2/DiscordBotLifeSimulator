# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_treasure_gull [treasure_map/after_treasure_gull.py]: let_it_keep_the_map on a win (in 2 to 8 days)
# --- End of story links ---

# The treasure map: the south quarter. It can come back until the piece is found.
# The line on it, and the dig, are engine/treasure_map.py's.

EVENT = {
    "id": "treasure_gull",
    "title": "Finders, Keepers",
    "description": "A gull lands on the wall next to you with half a sandwich and a torn bit of old map. There's a big S on it, for SOUTH, and a drawing of a chest with rays coming out of it.\n\nThe gull looks at you. It looks at the map. It has seen that you've seen.",
    "weight": 3,
    "conditions": {"flags": ["-map_piece_south", "-treasure_dug"]},
    "options": [
        {
            "label": "Offer a swap",
            "description": "You've got chips. It's got a map. Business is business.",
            "critical_success": "It takes one chip, shakes on it with a foot and gives you the sandwich too.",
            "success": "It's a fair trade: one map, one bag of chips, and nobody mentions vinegar.",
            "mild_success": "It takes all the chips, and then thinks about it, and then drops the map in a puddle.",
            "mild_failure": "It takes the chips. The talks have broken down.",
            "failure": "It takes the chips and the map, and your hat as a deposit.",
            "critical_failure": "It calls in its lawyers. There are about sixty of them.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
            "sets": {"flags": ["map_piece_south", "treasure_hunter"]},
        },
        {
            "label": "Chase it",
            "description": "Over the wall, through the bins, up the steps.",
            "critical_success": "You jump, it ducks, and you come down with the map in your teeth to a round of applause.",
            "success": "You corner it on a windbreak. It hands over the map, but it's not happy about it.",
            "mild_success": "It drops the map laughing.",
            "mild_failure": "You chase it as far as your knees will go, which is the second bin.",
            "failure": "You fall over the wall. It comes back to have a look at you.",
            "critical_failure": "It turns round and chases you. You end up on the bus with no ticket and no map.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["map_piece_south", "treasure_hunter"]},
        },
        {
            "label": "Pretend you haven't seen it",
            "description": "Look at the horizon. Whistle.",
            "critical_success": "You're so good at not caring that it brings the map over to show you, and forgets it.",
            "success": "It gets bored, eats the sandwich and leaves the map as a napkin.",
            "mild_success": "It takes an hour and a cold bottom, but it leaves the map.",
            "mild_failure": "It pretends it hasn't seen you either. It's better at it.",
            "failure": "It eats the map, slowly, looking at you.",
            "critical_failure": "It sits on your head to make you look. You go home like that.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "sets": {"flags": ["map_piece_south", "treasure_hunter"]},
        },
        {
            "label": "Let it keep the map",
            "description": "It found it. It's got dreams too.",
            "critical_success": "It salutes, and drops you half a sandwich. It's a good half.",
            "success": "It nods, once, one treasure hunter to another.",
            "mild_success": "It says something rude, but fondly.",
            "mild_failure": "It follows you home to ask what the trick is.",
            "failure": "It thinks you're up to something, and tells the others.",
            "critical_failure": "It takes this as weakness. It lives on your roof now.",
            "conduct": "kind",
            "effects": {"happiness": "+S"},
        },
    ],
}
