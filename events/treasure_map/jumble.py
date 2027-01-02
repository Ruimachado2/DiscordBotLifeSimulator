# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_treasure_jumble [treasure_map/after_treasure_jumble.py]: help_with_the_teas on a loss (in 2 to 8 days)
# --- End of story links ---

# The treasure map: the east quarter. It can come back until the piece is found.
# The line on it, and the dig, are engine/treasure_map.py's.

EVENT = {
    "id": "treasure_jumble",
    "title": "Lot Forty-Two",
    "description": "There's an auction in the church hall. Lot forty-two is 'a picture of a ship, badly done'. It really is. But the frame has come loose, and behind it you can see the corner of an old map with an E on it, for EAST.\n\nNobody else has noticed. The auctioneer has started, and he's very fast.",
    "weight": 3,
    "conditions": {"flags": ["-map_piece_east", "-treasure_dug"]},
    "options": [
        {
            "label": "Bid for the picture",
            "description": "Hand up, chin out.",
            "critical_success": "You scratch your ear at just the right moment and it's yours. The room gasps, mostly at the ship.",
            "success": "Going, going, gone, and it's yours. The ship is even worse up close.",
            "mild_success": "You bid against yourself twice, but you win.",
            "mild_failure": "You're outbid by somebody who really likes the ship, and pay for a tea cosy by mistake.",
            "failure": "You win lot forty-three. It's a mangle.",
            "critical_failure": "You sneeze. You've bought the hall, and the deposit is every bit as large as it sounds.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+S"},
            "money_lost": {"critical_failure": -250},
            "sets": {"flags": ["map_piece_east", "treasure_hunter"]},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Offer to mend the frame",
            "description": "You happen to have a small hammer.",
            "critical_success": "They're so grateful that they let you keep 'that old bit of paper', and give you a scone.",
            "success": "You mend it beautifully, and the paper from the back goes into your pocket.",
            "mild_success": "It's mended, in a way. The ship now looks as if it's sinking. The paper's yours.",
            "mild_failure": "You hammer your thumb and the frame falls off entirely. Everybody looks. You sit down.",
            "failure": "The picture comes to bits. You're asked to put the hammer on the table and step back.",
            "critical_failure": "You mend it to the wall, for good. The hall will have to be sold round it.",
            "checks": {"fitness": 1},
            "effects": {"social": "+S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
            "sets": {"flags": ["map_piece_east", "treasure_hunter"]},
        },
        {
            "label": "Slip the map out",
            "description": "Nobody's looking. Quick.",
            "critical_success": "Your hand goes in and out as quick as a flash. You even straighten the ship.",
            "success": "It slides out without a sound, and nobody notices.",
            "mild_success": "It tears a bit, very loudly. You cough for a full minute to cover it.",
            "mild_failure": "Your sleeve gets caught. It takes a long struggle with the picture to get free.",
            "failure": "You're caught with your arm in the ship. You say you're looking for the harbour.",
            "critical_failure": "The whole thing comes down, and so does the curtain, and there you are, holding a ship.",
            "conduct": "shifty",
            "checks": {"stress": -1},
            "effects": {"stress": "+XS", "happiness": "+M"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
            "sets": {"flags": ["map_piece_east", "treasure_hunter"]},
        },
        {
            "label": "Help with the teas",
            "description": "The urn needs somebody.",
            "critical_success": "You pour a hundred cups without a drip. They stand up when you leave.",
            "success": "It's warm, it's busy and somebody tells you their whole life. It was a good one.",
            "mild_success": "The biscuits run out, but you don't.",
            "mild_failure": "You put salt in one of the sugar bowls. You don't know which.",
            "failure": "The tea urn decides it doesn't like you.",
            "critical_failure": "The urn wins.",
            "conduct": "kind",
            "effects": {"social": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}
