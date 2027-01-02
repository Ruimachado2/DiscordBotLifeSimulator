# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_wait_eye_chart [waiting_rooms/after_wait_eye_chart.py]: read_what_you_see on a loss (in 2 to 8 days)
#   after_wait_eye_chart_well [waiting_rooms/after_wait_eye_chart_well.py]: read_what_you_see on a win (in 2 to 8 days)
# --- End of story links ---

# Read the Bottom Line

EVENT = {
    "id": "wait_eye_chart",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Read the Bottom Line",
    "description": "The optician's chart starts with a big E. The bottom line appears to say 'HELP ME', but you may be mistaken.",
    "options": [
        {
            "label": "Read what you see",
            "conduct": "honest",
            "description": "Just be honest.",
            "critical_success": "The optician goes pale, then thanks you. Nobody else has had eyes good enough. You're given free lens spray for life.",
            "success": "Your eyesight is excellent, and the chart is changed without comment.",
            "mild_success": "You get most of it. She prescribes squinting less.",
            "mild_failure": "You mistake the chart for a coat hook.",
            "failure": "You read the fire exit sign with great confidence.",
            "critical_failure": "You read for ten minutes. She points out you're facing the wall.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Memorise it from the door",
            "conduct": "shifty",
            "description": "Cheat, but with dignity.",
            "critical_success": "You recite it backwards as well. She wants you in a medical journal.",
            "success": "You say it all perfectly. No glasses for you.",
            "mild_success": "You get the lines right, in the wrong order.",
            "mild_failure": "They've changed the chart. You confidently read the old one.",
            "failure": "You're caught, and given the glasses with the thickest lenses in stock.",
            "critical_failure": "You're so convincing that she declares you need no sight test ever again. You walk into a lamp post.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "difficulty": "hard",
            "failure_effects": {"health": -15},
            "money_lost": {"failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_magazine_recipe",
                                "option": "memorise_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You once learned a whole recipe in a waiting room. A few letters are nothing.",
                    "failure": "You get the letters muddled with flour, butter and lemons.",
                },
            ],
        },
        {
            "label": "Order the fancy frames",
            "description": "If you must wear them, wear them well.",
            "critical_success": "They're stunning. You look like someone who's written three books.",
            "success": "They suit you, and you can see leaves again.",
            "mild_success": "Nice frames, slightly crooked.",
            "mild_failure": "They steam up every time you're about to say something clever.",
            "failure": "You sit on them on the way out.",
            "critical_failure": "They're so big that people stop you to ask why you're wearing windows.",
            "effects": {"money": "-S", "happiness": "+M", "social": "+S"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
