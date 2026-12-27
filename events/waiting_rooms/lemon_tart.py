# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_magazine_recipe [waiting_rooms/magazine_recipe.py]: finish_tearing_it_out on a win (in 2 days)
# --- End of story links ---

# The Tart from 1997

EVENT = {
    "id": "wait_lemon_tart",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "wait_magazine_recipe",
        "option": "finish_tearing_it_out",
        "outcome": "win",
        "in_days": 2,
    },
    "title": "The Tart from 1997",
    "description": "You still have that recipe from the waiting room. Today is the day. The pastry is already being difficult.",
    "options": [
        {
            "label": "Follow it to the letter",
            "description": "1997 knew what it was doing.",
            "critical_success": "Perfection. A neighbour smells it and weeps, remembering a spring they can't quite place.",
            "success": "A sharp, glorious tart. Well worth the crime.",
            "mild_success": "Tasty, with a base you could mend a shoe with.",
            "mild_failure": "It doesn't set. You drink it from a mug.",
            "failure": "The page asks for an ingredient that stopped being made in 1998.",
            "critical_failure": "The smoke alarm sings and the tart becomes a small black wheel.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {
                "rep": {
                    "neighbours": "+1",
                }
            },
        },
        {
            "label": "Improve on it",
            "description": "It needs chilli. Surely.",
            "critical_success": "A triumph nobody can explain. You're asked to make it for every occasion.",
            "success": "Bold and surprisingly good.",
            "mild_success": "Interesting. People say 'interesting' a lot.",
            "mild_failure": "It tastes of regret with a lemony finish.",
            "failure": "Your guests drink all the water in the house.",
            "critical_failure": "The oven door flies off in protest.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "difficulty": "hard",
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take it to the surgery",
            "description": "Give the page back, with interest.",
            "critical_success": "The receptionist takes one bite and marks your file 'see at once, always'.",
            "success": "The waiting room shares it out. You're the hero of the morning.",
            "mild_success": "They eat it, but still remember the page.",
            "mild_failure": "Nobody will touch food from a stranger in a room full of coughs.",
            "failure": "You drop it at the door, filling side down.",
            "critical_failure": "Someone recognises their own tear marks on the recipe and accuses you, loudly, of theft.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
