# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   play_chaise_return [amateur_dramatics/chaise_return.py]: borrow_one_from_a_stranger on a win (in 4 days)
# --- End of story links ---

# The Chaise Longue Hunt

EVENT = {
    "id": "play_borrow_chaise",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Chaise Longue Hunt",
    "description": "Act two cannot happen without a chaise longue, a long seat you can lie on. The props cupboard only has a deckchair and a stuffed fish.",
    "options": [
        {
            "label": "Borrow one from a stranger",
            "description": "Knock on the big house.",
            "critical_success": "The lady at the big house lends a genuine antique and buys twenty tickets.",
            "success": "A handsome chaise is yours until Sunday, because they trust you.",
            "mild_success": "You get one, smelling powerfully of dog, on loan till Sunday.",
            "mild_failure": "They lend you a small padded stool.",
            "failure": "They think you're planning to rob the house.",
            "critical_failure": "They set the sprinklers on you and then ring the director.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
        },
        {
            "label": "Build one",
            "description": "An old door and four tins.",
            "critical_success": "It's so handsome that a furniture shop asks who made it.",
            "success": "It holds a whole leading lady.",
            "mild_success": "It holds, if nobody breathes.",
            "mild_failure": "It's a door on tins and looks it.",
            "failure": "You staple yourself to the upholstery.",
            "critical_failure": "It collapses with the director on it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "difficulty": "hard",
            "failure_effects": {
                "health": -15,
            },
        },
        {
            "label": "Paint the deckchair",
            "description": "From the back rows, who'd know?",
            "critical_success": "From the back rows it looks so grand that the paper praises how real and old it looks.",
            "success": "Gold paint helps a lot.",
            "mild_success": "It passes, until someone tries to recline.",
            "mild_failure": "It folds up during the love scene.",
            "failure": "You're gold up to the elbows for a week.",
            "critical_failure": "It folds up with your fingers in it.",
            "effects": {
                "happiness": "+S",
            },
            "difficulty": "easy",
            "failure_effects": {
                "health": "-XS",
            },
        },
        {
            "label": "Fetch the one from Mallowmere",
            "description": "There's a lot of furniture at the Hall.",
            "conditions": {"flags": ["manor_settled"], "living": "own_place"},
            "critical_success": "Under the dust sheet is the finest chaise in the county. Ticket sales double on the rumour alone.",
            "success": "A magnificent chaise, and it's your own.",
            "mild_success": "It's lovely, and it took all day to get through the door.",
            "mild_failure": "It smells two hundred years old.",
            "failure": "A spring goes through the upholstery in act one.",
            "critical_failure": "It comes with a draught that follows the whole production about.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-XS"},
        },
    ],
}
