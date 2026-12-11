# The Baby Question

EVENT = {
    "id": "rel_baby_question",
    "stages": ["young_adult", "adult"],
    "max_age": 45,
    "conditions": {"partner": "married", "children": {"max": 1}},
    "title": "The Baby Question",
    "description": (
        "Your partner is holding a friend's baby at a barbecue. The baby "
        "grabs their nose and laughs. Your partner looks at you.\n\n"
        "You know exactly what that look means. So does everyone at the "
        "barbecue. Someone's uncle gives you a thumbs up."
    ),
    "options": [
        {
            "label": "Let's have a baby",
            "description": "Sleep is overrated anyway.",
            "success": "Nine months later, a tiny, furious person arrives and immediately sneezes on you. You've never been happier.",
            "failure": "It doesn't happen this time. You spend a lot of money on baby books you're now keeping 'just in case'.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+L", "stress": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"children": "+1"}
        },
        {
            "label": "Adopt",
            "description": "There's a kid out there who needs a home.",
            "success": "After months of paperwork you bring home a child who instantly reorganises your kitchen. They're perfect.",
            "failure": "The paperwork takes forever and costs a fortune, but one day the call comes. You're parents.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "-M", "happiness": "+L", "stress": "+S"},
            "sets": {"children": "+1"},
            "failure_sets": {"children": "+1"}
        },
        {
            "label": "Get a dog first",
            "description": "A practice baby. With fur.",
            "success": "You bring home a scruffy dog called Waffles. Waffles is a lot. You love Waffles.",
            "failure": "Waffles eats the sofa on the first day. You keep Waffles. You do not keep the sofa.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "money": "-XS"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"}
        },
        {
            "label": "Not right now",
            "description": "Maybe one day.",
            "success": "You have an honest chat and agree to wait. Your partner seems relieved too, honestly.",
            "failure": "Your partner is disappointed. The barbecue uncle gives you a thumbs down.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-XS"}
        }
    ]
}
