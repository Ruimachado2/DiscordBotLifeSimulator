# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_letterbox_pudding [post_office/letterbox_pudding.py]: feed_it_the_junk_mail on a win (in 4 to 12 days)
# --- End of story links ---

# The Letterbox with a Grudge

EVENT = {
    "id": "post_letterbox_with_teeth",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Letterbox with a Grudge",
    "description": "Your letterbox has begun snapping shut on fingers. Your fingers are covered in plasters, and the deliveries have stopped until something is done.",
    "options": [
        {
            "label": "Oil the hinge",
            "description": "Start with the obvious.",
            "critical_success": "It purrs. Now it sorts your post into good news and bad news, and keeps the bad.",
            "success": "A few drops and it's as gentle as anything.",
            "mild_success": "It's quieter, but still nips.",
            "mild_failure": "It licks up the oil and wants more.",
            "failure": "It gets you, hard, on the thumb.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "It swallows the oil can, the post and your fingertip.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
        },
        {
            "label": "Put up a box by the gate",
            "description": "Retire the old flap.",
            "critical_success": "Your gate box is so handsome that the whole street copies it and the council gives you a little grant.",
            "success": "The post arrives safe and dry. The old flap sulks.",
            "mild_success": "It works, though it leaks.",
            "mild_failure": "A snail family moves in and reads everything.",
            "failure": "You nail the box to the gate and the gate falls off.",
            "critical_failure": "The letterbox teaches the new box its ways. Now you've two, and one gate.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "money": "-XS",
                "happiness": "+M",
                "fitness": "+XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Feed it the junk mail",
            "description": "Perhaps it's only hungry.",
            "critical_success": "It grows fat and happy, and coughs up all the coins that have ever gone missing down the hall.",
            "success": "It munches the takeaway menus and settles down contentedly.",
            "mild_success": "It eats the menus and one birthday card.",
            "mild_failure": "It only wants the important things.",
            "failure": "It develops a taste for it and drags in a passing newspaper boy's whole bag.",
            "critical_failure": "It eats your bank letters, and the late charges find you anyway.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
