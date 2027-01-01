# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_face_down [gadgets/after_tech_face_down.py]: leave_it_where_it_is on a win (in 2 to 8 days)
#   after_tech_face_down_badly [gadgets/after_tech_face_down_badly.py]: leave_it_where_it_is on a loss (in 2 to 8 days)
# --- End of story links ---

# Face Down on the Pavement

EVENT = {
    "id": "tech_face_down",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Face Down on the Pavement",
    "description": (
        "Your phone has left your hand, turned over twice and landed face down. Until you pick "
        "it up, the screen is both fine and not fine."
    ),
    "options": [
        {
            "label": "Turn it over",
            "description": "Be brave.",
            "critical_success": "Not a mark. Better still, an old crack has healed. You decide not to ask.",
            "success": "Perfectly fine. You walk on feeling blessed.",
            "mild_success": "A chip in the corner. You can live with that.",
            "mild_failure": "A crack runs across every face in your photos.",
            "failure": "It's a spider's web from edge to edge, and needs mending.",
            "critical_failure": "It's shattered, buzzing and stuck on a call to someone you've been avoiding.",
            "money_lost": {"failure": "-S", "critical_failure": -160},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave it where it is",
            "description": "Stay in the good timeline.",
            "critical_success": "A passer-by picks it up, finds it spotless and also hands you a note they found under it.",
            "success": "After a restful hour you peek. All is well.",
            "mild_success": "A small scratch, discovered much later.",
            "mild_failure": "A pigeon takes an interest.",
            "failure": "A man with a pram runs it over while you're still deciding.",
            "critical_failure": "A goose picks it up and walks off, and you have to buy another.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
        },
        {
            "label": "Do without it",
            "description": "Look up at the world for once.",
            "critical_success": "You see a fox, a rainbow and an old friend of the family. You feel reborn.",
            "success": "A lovely, unbothered day. People have faces.",
            "mild_success": "It's nice, though you keep patting your pocket.",
            "mild_failure": "You don't know the time, the way or anyone's number.",
            "failure": "You miss something everyone talks about for a week.",
            "critical_failure": "You ask a stranger the time so intensely that they cross the road, then the town.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
    ],
}
