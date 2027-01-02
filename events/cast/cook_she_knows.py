# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_cook_the_napkin [cast/cook_the_napkin.py]: use_margarine on a win (in 6 to 18 days)
# May book:
#   cast_cook_dinner_line [cast/cook_dinner_line.py]: bake_one_with_butter_right_now on a big win (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# She Knows

EVENT = {
    "id": "cast_cook_she_knows",
    "title": "She Knows",
    "description": "{cook} is at your door in her apron, arms folded. She hasn't said anything. She is holding a tub of margarine.",
    "after": {
        "event": "cast_cook_the_napkin",
        "option": "use_margarine",
        "outcome": "win",
        "in_days": [6, 18],
    },
    "once": True,
    "conditions": {"cast": {"cook": "met"}},
    "options": [
        {
            "label": "Admit it",
            "key": "own_up",
            "conduct": "honest",
            "description": "Hang your head.",
            "critical_success": "She's so pleased by your honesty that she gives you the other recipe, the one for the good days.",
            "success": "'Well,' she says, 'at least you've told me.' She makes a real one with you.",
            "mild_success": "You're let off with a long look.",
            "mild_failure": "You own up to the wrong thing as well.",
            "failure": "She makes you say 'butter' until you mean it.",
            "critical_failure": "She puts you on washing up. Hers. There's a lot.",
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"cook": "+2"}},
        },
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "Margarine? What's margarine?",
            "critical_success": "You're so convincing that she apologises and leaves you a crumble.",
            "success": "She narrows her eyes and lets it go.",
            "mild_success": "She lets it go for now.",
            "mild_failure": "You've got a bit on your chin.",
            "failure": "She finds the tub in your bin.",
            "critical_failure": "You swear on her own recipe. A spoon bends.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "failure_sets": {"cast": {"cook": "-2"}},
        },
        {
            "label": "Bake one with butter, right now",
            "description": "Actions, not words.",
            "critical_success": "It's better than hers. She says it isn't, and takes it home.",
            "success": "She tastes it, nods once and puts the margarine away.",
            "mild_success": "'Better,' she says.",
            "mild_failure": "You've run out of butter halfway.",
            "failure": "The top burns.",
            "critical_failure": "You set the tea towel alight and need a new one, and a new tray.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"cook": "+1"}},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
    ],
}
