# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_backflip_boast [daredevils/after_dare_backflip_boast.py]: do_a_forward_roll_and_call_it_a_backflip on a loss (in 2 to 8 days)
#   after_dare_backflip_boast_well [daredevils/after_dare_backflip_boast_well.py]: do_a_forward_roll_and_call_it_a_backflip on a win (in 2 to 8 days)
#   dare_backflip_encore [daredevils/backflip_encore.py]: do_the_backflip on a win (in 3 days)
# --- End of story links ---

# Claiming you can do a backflip. Now you have to prove it.

EVENT = {
    "id": "dare_backflip_boast",
    "title": "You Said You Could Do a Backflip",
    "description": (
        "At a party, {name} said, very loudly, that they could do a backflip. They cannot do "
        "a backflip. They've never done a backflip. But everyone has heard, the furniture has "
        "been pushed back, and twenty phones are pointing at you.\n\n"
        "Someone starts a slow clap."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Do the backflip",
            "description": "How hard can it be? You've seen it done.",
            "critical_success": "A perfect, soaring backflip. The room explodes. Nobody will ever stop asking you to do it again.",
            "success": "You land it! Wobbly, but on your feet. Everyone wants to see it again.",
            "mild_success": "You land it on your knees. Everyone counts it. Now they want an encore.",
            "mild_failure": "You land on your head, but it's on the sofa. Mostly fine.",
            "failure": "You land on your head on the floor. The party goes quiet.",
            "critical_failure": "You land on your neck, which is not where backflips should land.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "followup": {"event": "dare_backflip_encore", "in_days": 3},
            "deadly": "Did a backflip they had never done before",
        },
        {
            "label": "Do a forward roll and call it a backflip",
            "description": "Confidence is half the trick.",
            "critical_success": "You roll and announce 'Reverse backflip!' so confidently that the whole party believes you. They chant.",
            "success": "A decent forward roll. People laugh, and you laugh with them.",
            "mild_success": "A wonky roll. A few people clap politely.",
            "mild_failure": "You roll into the coffee table.",
            "failure": "You roll into the coffee table, which has drinks on it, which go on the host.",
            "critical_failure": "You roll out of the patio doors and into the pond.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"health": -20, "social": "-S"},
            "critical_failure_effects": {"health": -20, "social": -15},
        },
        {
            "label": "Admit you made it up",
            "conduct": "honest",
            "description": "Honesty. Painful honesty.",
            "critical_success": "Your honesty is so charming that someone teaches you a proper safe cartwheel instead. You make a new friend.",
            "success": "People laugh, and someone else admits they can't do one either. Bonding.",
            "mild_success": "A bit embarrassing, but it passes quickly.",
            "mild_failure": "People are disappointed. Twenty phones go back in pockets.",
            "failure": "You're called 'Backflip' all year, sarcastically.",
            "critical_failure": "The video of you admitting it goes viral under 'Biggest Liar'.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Fake an urgent phone call",
            "conduct": "shifty",
            "description": "'Sorry, it's my nan. Must go.'",
            "critical_success": "Your fake call is so convincing that the party ends in a group hug for your nan.",
            "success": "You slip away. Nobody follows. The backflip is forgotten by Monday.",
            "mild_success": "You escape, but someone says 'next time' in a scary way.",
            "mild_failure": "Your phone rings for real during the fake call. It's your nan.",
            "failure": "Everyone saw your phone was off.",
            "critical_failure": "Your nan was at the party. She saw everything.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"happiness": -20, "stress": 20},
        },
    ],
}
