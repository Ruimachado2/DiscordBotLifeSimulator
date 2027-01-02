# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_conduct_shifty_consultant [conduct/after_conduct_shifty_consultant.py]: pretend_to_be_your_own_lodger on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# People know what they're like (known_shifty, engine/conduct.py).

EVENT = {
    "id": "conduct_shifty_consultant",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["known_shifty"]},
    "title": "They Say You're the One to Ask",
    "description": "There's a queue at your back door. The people are quiet and hiding their faces, and first is the lollipop lady. She needs **an excuse**. A really good one, by Thursday. They all do, and people say that nobody makes them like you.",
    "options": [
        {
            "label": "Open for business",
            "description": "Excuses, one coin. Alibis, by arrangement.",
            "conduct": "shifty",
            "critical_success": "You sell out by lunchtime. The town spends a glorious week at the bedside of the same sick aunt, and you count coins into a biscuit tin.",
            "success": "You do a dozen, all different, with a flood, a goat and a funeral. Not one comes back.",
            "mild_success": "You run out of aunts by three o'clock, but the money's decent.",
            "mild_failure": "You give two people the same excuse, and they work in the same office. You refund them both.",
            "failure": "The lollipop lady uses hers on the wrong Thursday. She wants to talk to you, and so does her lollipop.",
            "critical_failure": "You sold the vicar's excuse to the bishop. They compare notes. They're both at the back door now, and they aren't queuing.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Tell them all to own up",
            "description": "From you, of all people.",
            "conduct": "honest",
            "critical_success": "There's a long silence. Then the lollipop lady goes and does it. Then all of them do. It's the most peaceful Thursday the town's ever had, and they blame you for it, warmly.",
            "success": "They're so surprised that they try it. Most of them are forgiven by teatime.",
            "mild_success": "They nod slowly. 'Oh, that's good,' says one. 'That's very good. They'll never see it coming.'",
            "mild_failure": "They laugh until someone has to sit down. You're not sure you were joking.",
            "failure": "They think it's a trick. They spend the week working out what you're up to.",
            "critical_failure": "They own up, all at once, to everything, including your part in it.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Pretend to be your own lodger",
            "description": "'Never heard of them.'",
            "conduct": "shifty",
            "critical_success": "You do the voice, the limp and a moustache made of string. They leave a message for you with you, and a tip for the lodger.",
            "success": "They believe every word. They go away, and you have a quiet afternoon as somebody else.",
            "mild_success": "They don't believe you, but they admire it. Two of them take notes.",
            "mild_failure": "The moustache drops into the lollipop lady's bag. She hands it back without a word.",
            "failure": "They ask the lodger instead. The lodger turns out to be a very good listener, and it takes four hours.",
            "critical_failure": "They tell the lodger exactly what they think of you. All of it. In turn.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+XS"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
