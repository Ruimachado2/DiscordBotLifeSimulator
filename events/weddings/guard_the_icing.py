# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wed_top_tier [weddings/top_tier.py]: stand_to_attention on a win (in 2 days)
# --- End of story links ---

# Guard the Icing

EVENT = {
    "id": "wed_guard_the_icing",
    "stages": ["teen", "young_adult"],
    "title": "Guard the Icing",
    "description": "Your job until the cutting is to stand by the wedding cake and let nothing touch it. A wasp, a toddler and a suspicious breeze have other ideas.",
    "options": [
        {
            "label": "Stand to attention",
            "description": "Do not blink.",
            "critical_success": "Not a crumb is disturbed. The couple are so moved they shake your hand twice.",
            "success": "The cake reaches the cutting in perfect condition.",
            "mild_success": "One small finger-mark, round the back where nobody looks.",
            "mild_failure": "The toddler gets a whole sugar rose.",
            "failure": "You blink. The bottom tier now has a face in it.",
            "critical_failure": "You topple into it yourself and are asked to contribute to a new one.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "demon_haunting",
                        ],
                    },
                    "success": "Pib is under the table the whole time. You don't blink once, and the cake survives.",
                    "failure": "Pib dares you to blink. The bottom tier now has a face in it, with horns.",
                },
            ],
        },
        {
            "label": "Build a barricade",
            "description": "Chairs, menus, one umbrella.",
            "critical_success": "Your fort is so fine that guests photograph it instead of the couple.",
            "success": "Nothing gets through.",
            "mild_success": "It holds, although the couple can't get in either for a while.",
            "mild_failure": "The wasp flies over the top.",
            "failure": "The umbrella opens and takes the sugar bride with it.",
            "critical_failure": "The fort falls inwards. There is icing on the ceiling.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Test a tiny corner",
            "description": "For safety.",
            "critical_success": "Delicious, nobody can see it and you even repair it with a mint. The perfect crime.",
            "success": "Very good cake. Nobody will ever know.",
            "mild_success": "Someone notices the dent but blames the wasp.",
            "mild_failure": "You have icing on your nose during the photos.",
            "failure": "The whole side slides off after your fork.",
            "critical_failure": "The couple cut the cake and find your tooth brace. Or somebody's.",
            "difficulty": "hard",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": -15, "social": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
    ],
}
