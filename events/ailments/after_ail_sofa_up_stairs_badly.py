# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_sofa_up_stairs [ailments/sofa_up_stairs.py]: direct_from_the_top on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows ail_sofa_up_stairs, when "direct_from_the_top" went badly.

EVENT = {
    "id": "after_ail_sofa_up_stairs_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_sofa_up_stairs",
        "option": "direct_from_the_top",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Left and Right",
    "description": "Since your turn directing that sofa from the top of the stairs went so badly, you've not been sure of **left and right**. A lost delivery driver has just asked you the way.",
    "options": [
        {
            "label": "Give directions anyway",
            "description": "Point with great confidence",
            "critical_success": "Every turn is perfect. The driver is so pleased that a spare box of biscuits comes your way.",
            "success": "You point, they go, and it's right. Healing has begun.",
            "mild_success": "You only get there by saying 'the side with the chip shop'.",
            "mild_failure": "They're back in ten minutes, having met the sea.",
            "failure": "You send the lorry up a lane it cannot possibly turn round in.",
            "critical_failure": "The driver follows your directions into your own front wall.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Draw an L on your hand",
            "description": "Both hands, to compare",
            "critical_success": "It's so useful that you start a small craze. Half the road has letters on their hands.",
            "success": "L and R. You haven't been wrong since.",
            "mild_success": "It works when you remember which way up your hands go.",
            "mild_failure": "You read the L in a mirror and get very confused.",
            "failure": "It's washed off by rain at the crucial moment.",
            "critical_failure": "It's permanent marker, and you've written L on both.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Get in and show them",
            "description": "Ride along in the cab",
            "critical_success": "You guide them there by pointing with your whole arm, and they buy you lunch.",
            "success": "A nice ride and a short walk home.",
            "mild_success": "You get there. The walk home is longer than you'd expected.",
            "mild_failure": "You sit on the sandwiches.",
            "failure": "You both get lost together, which is at least company.",
            "critical_failure": "The driver forgets you're aboard and you wake up at a depot.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "fitness": "+XS"},
        },
    ],
}
