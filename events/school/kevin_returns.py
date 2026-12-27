# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_class_stick_insect [school/class_stick_insect.py]: make_kevin_a_luxury_twig_palace, follow_the_care_sheet_to_the_letter on a win (in 6 to 20 days)
# --- End of story links ---

# Kevin the stick insect comes back for another weekend (school_class_stick_insect).

EVENT = {
    "id": "school_kevin_returns",
    "stages": ["teen"],
    "once": True,
    "after": [
        {
            "event": "school_class_stick_insect",
            "option": "make_kevin_a_luxury_twig_palace",
            "outcome": "win",
            "in_days": [6, 20],
        },
        {
            "event": "school_class_stick_insect",
            "option": "follow_the_care_sheet_to_the_letter",
            "outcome": "win",
            "in_days": [6, 20],
        },
    ],
    "title": "Kevin Has Asked for You",
    "description": "Mr Hartley stops you in the corridor, holding Kevin's jar. Since that weekend at yours, Kevin has refused to go home with anyone else. There are also now thirty-one eggs, and everyone is looking at you as if this is your doing.",
    "options": [
        {
            "label": "Take the whole family home",
            "description": "Kevin and thirty-one possibles.",
            "critical_success": "All thirty-one hatch and line up along the curtain rail. The school gives you a certificate with a drawing of a twig.",
            "success": "A quiet weekend of very small twigs. Mr Hartley says you're a natural.",
            "mild_success": "Some hatch. You're fairly sure. It's hard to tell them from the house plant.",
            "mild_failure": "Your mum finds one in the butter and you are all asked to leave the kitchen.",
            "failure": "They get out of the jar and you spend a week checking every twig in the house.",
            "critical_failure": "Your dad puts the jar out with the garden waste by mistake, and Monday is spent in the compost heap.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Share the eggs round the class",
            "conduct": "kind",
            "description": "A Kevin for every home.",
            "critical_success": "Every pupil gets one, and for a month you are all united by a shared, very still responsibility. You are the hero.",
            "success": "The class takes them gladly. You make some new friends over leaf supplies.",
            "mild_success": "About half the class say yes. The other half say 'what eggs?' and walk off.",
            "mild_failure": "Three parents write letters. One of them is in capitals.",
            "failure": "Somebody trades theirs for a fruit pastille and Mr Hartley holds you responsible.",
            "critical_failure": "The eggs get mixed up with someone's poppy seed roll, and nobody will discuss what happened next.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Say you've retired from insects",
            "description": "You've done your weekend.",
            "critical_success": "Mr Hartley understands, and Kevin appears to wave a leg. You leave with your head high and your weekends free.",
            "success": "He sighs and gives the jar to the next name in the hat. Kevin will cope.",
            "mild_success": "Kevin watches you go. It takes a while, as he doesn't turn round.",
            "mild_failure": "Mr Hartley says 'I thought you cared', loudly, outside the science block.",
            "failure": "The class hears you abandoned your children. It's a long week.",
            "critical_failure": "Kevin escapes that afternoon and is found in your bag. Nobody believes you didn't plan it.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
