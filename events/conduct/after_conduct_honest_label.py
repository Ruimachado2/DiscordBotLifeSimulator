# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   conduct_honest_label [conduct/honest_reference.py]: taste_it_first on a win (in 2 to 8 days)
# --- End of story links ---

# Follows conduct_honest_label, when "taste_it_first" went well.

EVENT = {
    "id": "after_conduct_honest_label",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "conduct_honest_label",
        "option": "taste_it_first",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["known_honest"]},
    "title": "The Honest Taster",
    "description": "You tasted the man's 'MEAT-STYLE' tins, said what you thought, and it helped him a lot. Now a whole **queue of vans** is parked outside, every driver holding a spoon.",
    "options": [
        {
            "label": "Taste them all",
            "description": "Someone's got to.",
            "critical_success": "You're so good at it that a proper food firm hires you for the day, and pays handsomely.",
            "success": "Nineteen tins, nineteen honest verdicts, nineteen grateful drivers.",
            "mild_success": "You get halfway and need a lie down.",
            "mild_failure": "Saying one tin was 'FISH-LIKE' was a mistake.",
            "failure": "You're ill in the third van.",
            "critical_failure": "You lose your sense of taste and regain it somewhere around your elbow.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"health": 1},
            "conduct": "honest",
        },
        {
            "label": "Charge for your opinion",
            "description": "Truth doesn't come free.",
            "critical_success": "They pay in advance, double, and fight over who goes first.",
            "success": "A steady little earner, one spoonful at a time.",
            "mild_success": "Two pay. The rest drive off.",
            "mild_failure": "One pays you in tins.",
            "failure": "They say you only care about money now, and write it on their vans.",
            "critical_failure": "The council arrives to ask for your tasting licence and a fine.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send them away",
            "description": "Your mouth is closed.",
            "critical_success": "The last driver is so moved that he leaves you a crate of actual, proper food.",
            "success": "They go, respectfully. It was an honest no.",
            "mild_success": "Most go. One waits with a single hopeful spoon.",
            "mild_failure": "They toot until teatime.",
            "failure": "They say you've got too grand for tins.",
            "critical_failure": "They leave the tins on your step. Some are ticking.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
