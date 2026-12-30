# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ambition_family_made [ambitions/fulfilled_family.py]: say_you_re_too_busy on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows ambition_family_made, when "say_you_re_too_busy" went badly.

EVENT = {
    "id": "after_ambition_family_made",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ambition_family_made",
        "option": "say_you_re_too_busy",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["fulfilled_family"]},
    "title": "Still in the Window",
    "description": "You told the photographer you were too busy, and he didn't take it lying down. He's still making a fuss on the high street, and now he's selling **tickets to a talk about people who won't sit still**.",
    "options": [
        {
            "label": "Sit for him after all",
            "description": "Velvet chair, painted waterfall, deep breath.",
            "critical_success": "It's a triumph. He weeps, takes everything down and gives you a print so handsome that you hardly know yourself.",
            "success": "One click and it's over. He's perfectly happy.",
            "mild_success": "He gets your good side, more or less.",
            "mild_failure": "He takes four hundred, and charges for the film.",
            "failure": "You sneeze in every single one.",
            "critical_failure": "The velvet chair collapses and he puts that in the window.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Go to the talk",
            "description": "Heckle from the front row.",
            "critical_success": "You give your side so well that the audience demands he pays you a fee for the likeness.",
            "success": "He sees you, goes pink and changes the subject to marrows.",
            "mild_success": "You get one good remark in before the interval.",
            "mild_failure": "You're made to stand up as Exhibit A.",
            "failure": "Everyone agrees with him, including you, by the end.",
            "critical_failure": "He photographs your face while you're shouting. It's his finest work.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Stay in until he tires",
            "description": "Curtains drawn, kettle on.",
            "critical_success": "He gives up by Monday, and you've had the cosiest week of the year.",
            "success": "He drifts off to bother somebody with a better chin.",
            "mild_success": "He only peers in twice.",
            "mild_failure": "He has a very long lens.",
            "failure": "You run out of milk and get snapped in your dressing gown.",
            "critical_failure": "He sends a drone made from a kite.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
