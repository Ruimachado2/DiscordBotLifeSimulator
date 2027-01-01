# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_treasure_sofa [treasure_map/after_treasure_sofa.py]: sit_down_and_forget_about_it on a loss (in 2 to 8 days)
# --- End of story links ---

# The treasure map: the north quarter. It can come back until the piece is found.
# The line on it, and the dig, are engine/treasure_map.py's.

EVENT = {
    "id": "treasure_sofa",
    "title": "Down the Back of the Sofa",
    "description": "You lose a coin down the back of the sofa and go in after it, up to the shoulder. There's the coin. There's another hand, briefly. And there's a piece of old paper, torn on two sides, with a compass on it and the word NORTH.\n\nIt's a quarter of a map. The sofa doesn't want to let go of it.",
    "weight": 3,
    "conditions": {"flags": ["-map_piece_north", "-treasure_dug"]},
    "options": [
        {
            "label": "Pull",
            "description": "It's only a sofa.",
            "critical_success": "It comes out with a pop, along with nine coins and a spoon you'd been missing since school.",
            "success": "You put a foot on the armrest and win. The sofa sulks.",
            "mild_success": "It comes, with a good deal of fluff. The fluff may be alive.",
            "mild_failure": "The sofa pulls back. You're both quite tired now.",
            "failure": "You lose a sleeve. It hands you back the cuff.",
            "critical_failure": "It takes the arm in as far as the ear, and you're found there by somebody who only came about the meter.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+XS"},
            "sets": {"flags": ["map_piece_north", "treasure_hunter"]},
        },
        {
            "label": "Reason with it",
            "description": "You've sat on it for years. That must count.",
            "critical_success": "It lets go at once. You hadn't realised how much it had wanted to talk.",
            "success": "You promise to turn the cushions. The paper slides out by itself.",
            "mild_success": "It wants the cushions turned first. You turn them. It gives you the paper, slowly.",
            "mild_failure": "It creaks. You think that's a no.",
            "failure": "It tells you, in creaks, what it thinks of your trousers.",
            "critical_failure": "Somebody walks in while you're begging a sofa. You carry on, because stopping would look worse.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "sets": {"flags": ["map_piece_north", "treasure_hunter"]},
        },
        {
            "label": "Go in for it",
            "description": "Both arms, head first, with a torch.",
            "critical_success": "You're gone for twenty minutes. You come out with the paper, a tan and a stamp in your passport.",
            "success": "It's bigger inside than you'd thought. The paper was by the lamp.",
            "mild_success": "You get it, but you come out of a different sofa.",
            "mild_failure": "You see it, just there, past the biscuit. You can't get past the biscuit.",
            "failure": "You come out empty-handed with a crick in your neck.",
            "critical_failure": "You go in past the shoulders, then the knees, then the feet. Something in there is very pleased to have company, and it isn't letting you go. The sofa burps.",
            "difficulty": "hard",
            "checks": {"health": 1},
            "effects": {"happiness": "+M"},
            "sets": {"flags": ["map_piece_north", "treasure_hunter"]},
            "deadly": "Went head first down the back of the sofa and was not returned",
        },
        {
            "label": "Sit down and forget about it",
            "description": "It's a sofa. It's for sitting.",
            "critical_success": "It's the best sit you've ever had. The sofa forgives you for everything.",
            "success": "You have a very nice sit, and something under you rustles.",
            "mild_success": "It's a bit lumpy, but so is life.",
            "mild_failure": "You can feel the paper through the cushion, all evening.",
            "failure": "It slowly tips you out.",
            "critical_failure": "It folds up with you in it. It isn't even that kind of sofa.",
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
