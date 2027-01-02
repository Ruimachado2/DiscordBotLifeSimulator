# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_paint_names [diy/paint_names.py]: peach on a win (in 2 days)
# --- End of story links ---

# The Peach Spreads

EVENT = {
    "id": "diy_wet_paint_visitors",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Peach Spreads",
    "after": {"event": "diy_paint_names", "option": "peach", "outcome": "win", "in_days": 2},
    "description": "A small queue has formed outside. Word of your Aggressive Peach wall has spread, and people would like to stand near it for confidence.",
    "options": [
        {
            "label": "Charge admission",
            "description": "Confidence isn't free.",
            "critical_success": "They queue round the block and leave changed people. You make a tidy pile.",
            "success": "A steady trickle of paying customers. Lovely.",
            "mild_success": "A few pay. Most say they only looked.",
            "mild_failure": "Someone demands their money back for not feeling bolder.",
            "failure": "A customer leans on the wall and you have to repaint.",
            "critical_failure": "The council shuts you down as an unlicensed attraction and fines you.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Let them in for free",
            "conduct": "kind",
            "description": "Share the peach.",
            "critical_success": "Shy people leave feeling brave and loud. The street adores you for it.",
            "success": "Everyone leaves feeling more confident and someone brings cake.",
            "mild_success": "They're nice, but there are so many shoes.",
            "mild_failure": "One visitor won't leave.",
            "failure": "Someone touches the wall, then every other surface.",
            "critical_failure": "Feeling brave after the wall, your visitors reorganise your cupboards and won't listen to any complaints.",
            "checks": {"happiness": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Paint it beige",
            "description": "End this.",
            "critical_success": "The beige is so soothing that the queue lies down and naps. Peace at last.",
            "success": "The crowd drifts away, disappointed. Bliss.",
            "mild_success": "The peach shows through a little. So does one visitor.",
            "mild_failure": "Beige takes three coats and all day.",
            "failure": "The queue boos you through the window.",
            "critical_failure": "The peach comes back through the beige, angrier.",
            "difficulty": "easy",
            "effects": {"stress": "-M", "money": "-XS"},
        },
    ],
}
