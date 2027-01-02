# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_early_hoover [neighbours/early_hoover.py]: bang_the_ceiling_with_a_broom on a loss (in 3 to 7 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "neighbour_something_bigger",
    "conditions": {"living": ["shared", "own_place"]},
    "after": {
        "event": "neighbour_early_hoover",
        "option": "bang_the_ceiling_with_a_broom",
        "outcome": "loss",
        "in_days": [3, 7],
    },
    "title": "They've Bought Something Bigger",
    "description": "It's 6.45 on Sunday. You're ready: you've been awake since six, listening. But it isn't the hoover. It's **an industrial floor polisher**, a huge machine like they use in stations. A cup slides slowly across your bedside table and jumps.\n\nThey haven't forgotten the broom.",
    "options": [
        {
            "label": "Go up with a plate of toast",
            "description": "And look tired at them.",
            "conduct": "kind",
            "critical_success": "They hadn't been able to sleep either, not since the broom. You eat the toast together on the shiniest floor in the county. Sundays are quiet now, and there's usually marmalade.",
            "success": "They look at the toast. They look at you. The polisher goes back on Monday.",
            "mild_success": "They take the toast and move it to eight o'clock.",
            "mild_failure": "They can't eat bread. They take it as another attack, like the broom.",
            "failure": "You step on to the floor. You're at the other end of the flat before you can say 'toast'.",
            "critical_failure": "You step on to the floor. It's been polished to glass. You go through the kitchen and clean over the balcony, and that's the end of you. The toast lands butter side up.",
            "checks": {"social": 1},
            "effects": {"stress": "-L", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "sets": {"rep": {"neighbours": "+1"}},
            "deadly": "Fell off a balcony while holding a plate of toast",
        },
        {
            "label": "Learn the trumpet",
            "description": "You can start at 6.44.",
            "critical_success": "You've a gift. By the third Sunday there's a brass band's worth of people on the stairs, and the polisher keeps time.",
            "success": "One long low note, at 6.44, straight up at the ceiling. It's never heard from again.",
            "mild_success": "You're awful, which is the point. You reach an understanding, and swap Sundays.",
            "mild_failure": "It turns out that they love the trumpet. They'd like something livelier.",
            "failure": "You hurt your lip, and the caretaker takes the trumpet away. The polisher stays.",
            "critical_failure": "The ceiling light comes down on you in the middle of a scale. There's clapping from above.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"stress": 20, "health": -15},
        },
        {
            "label": "Write to the council",
            "description": "There's a department for noise. It's very quiet.",
            "critical_success": "A woman comes in felt slippers with a small machine. She listens for one minute, goes upstairs, and comes back with the plug.",
            "success": "They get a letter. It's a very soft letter, but it works.",
            "mild_success": "You're sent a form about the noise and a pair of earplugs. The earplugs are superb.",
            "mild_failure": "The council rings back. They can't hear what you're saying over the noise.",
            "failure": "They come at a quarter to eight. It's silent. They measure your breathing, and it's too loud.",
            "critical_failure": "They look into it and find that there was a complaint before yours. It's about a broom.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"council": "+1", "neighbours": "-1"}},
        },
    ],
}
