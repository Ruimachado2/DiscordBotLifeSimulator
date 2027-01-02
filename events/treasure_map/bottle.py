# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_treasure_bottle [treasure_map/after_treasure_bottle.py]: write_back on a win (in 2 to 8 days)
# --- End of story links ---

# The treasure map: the west quarter. It can come back until the piece is found.
# The line on it, and the dig, are engine/treasure_map.py's.

EVENT = {
    "id": "treasure_bottle",
    "title": "A Message in a Bottle of Pop",
    "description": "There's a bit of old paper rolled up in your bottle of pop. You're sure it wasn't there when you opened it. It has a W on it, for WEST, a dotted line and a small skull that looks as if it's trying not to laugh.\n\nThe neck of the bottle is very narrow. The paper is not.",
    "weight": 3,
    "conditions": {"flags": ["-map_piece_west", "-treasure_dug"]},
    "options": [
        {
            "label": "Drink it all and shake",
            "description": "First things first.",
            "critical_success": "You drink it in one go, do an enormous burp and the paper shoots out into your hand.",
            "success": "It takes some shaking, but out it comes, sticky and you can still read it.",
            "mild_success": "You get it out, and most of the pop is down your front.",
            "mild_failure": "You drink it all. The paper stays put. Now you've got hiccups.",
            "failure": "You shake first. You'd meant to do that second.",
            "critical_failure": "You swallow the paper. You read it later, but you won't be telling anyone.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S"},
            "sets": {"flags": ["map_piece_west", "treasure_hunter"]},
        },
        {
            "label": "Fish it out with a bent fork",
            "description": "Tongue out, one eye shut.",
            "critical_success": "One twist, and it unrolls itself on the table like a tiny carpet.",
            "success": "It takes an hour and it's the best hour of your week.",
            "mild_success": "It comes out in two bits, but they fit.",
            "mild_failure": "The fork's in there now too.",
            "failure": "The fork, the spoon and a bit of string are in there now too.",
            "critical_failure": "Your finger's in there. You go to bed like that. You go out like that.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "sets": {"flags": ["map_piece_west", "treasure_hunter"]},
        },
        {
            "label": "Smash the bottle",
            "description": "Outside, with goggles.",
            "critical_success": "It breaks clean in half. You keep both halves. They make lovely vases.",
            "success": "One tap and it's done. You sweep up like a grown-up.",
            "mild_success": "It bounces, twice, and then it breaks.",
            "mild_failure": "It bounces. You run out of tapping and go to bed.",
            "failure": "It bounces through a window. It's your window.",
            "critical_failure": "It bounces through a window. It isn't your window.",
            "difficulty": "easy",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S"},
            "money_lost": {"failure": "-XS", "critical_failure": -110},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "sets": {"flags": ["map_piece_west", "treasure_hunter"]},
        },
        {
            "label": "Write back",
            "description": "It's only polite. Put your own note in and send it off.",
            "critical_success": "By evening the bottle's back, with a reply: 'Thank you. Nobody ever does.' There's a boiled sweet too.",
            "success": "You wave it off down the drain. It feels like the right thing to have done.",
            "mild_success": "It floats for a bit and goes the wrong way, but it goes.",
            "mild_failure": "It comes back. 'Not known at this address.'",
            "failure": "The council returns it with a leaflet about drains.",
            "critical_failure": "It blocks the drain, and the drain writes back.",
            "conduct": "kind",
            "effects": {"happiness": "+S"},
        },
    ],
}
