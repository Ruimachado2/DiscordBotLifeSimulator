# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_something_unzipping [camping/something_unzipping.py]: ask_who_s_there on high failure (in 4 to 12 days)
# May book:
#   camp_about_the_milk [camping/about_the_milk.py]: leave_some_on_the_step on high failure (in 2 to 6 days)
# --- End of story links ---

# About Those Teabags

EVENT = {
    "id": "camp_about_those_teabags",
    "after": {
        "event": "camp_something_unzipping",
        "option": "ask_who_s_there",
        "outcome": "failure",
        "in_days": [4, 12],
    },
    "once": True,
    "title": "About Those Teabags",
    "description": "A note on damp paper is under your door. It's in the same voice you heard through the tent, somehow. It says it is still after those teabags.",
    "options": [
        {
            "label": "Leave some on the step",
            "description": "A full box, and no questions.",
            "critical_success": "By morning the box is gone and your porch light, broken for months, is working.",
            "success": "The teabags go. A thank-you is scratched very neatly on the step.",
            "mild_success": "Half are taken. It clearly has opinions about your brand.",
            "mild_failure": "They're still there, but counted.",
            "failure": "It takes the teabags and asks, by note, about milk.",
            "critical_failure": "It takes the teabags, the milk and the doormat.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Sit up and wait for it",
            "description": "This ends tonight.",
            "critical_success": "You meet at last over two mugs. You never describe it afterwards, but you're smiling.",
            "success": "You shout through the letterbox that it's welcome at a sensible hour. It agrees.",
            "mild_success": "You nod off and wake under a tucked-in blanket.",
            "mild_failure": "You see only the letterbox flap, waving.",
            "failure": "You sit up all night. It comes at five past, when you've gone to bed.",
            "critical_failure": "You leap out at the milkman, who takes it badly.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Write 'NO TEABAGS' and pin it up",
            "description": "Firm, but fair.",
            "critical_success": "It writes back to apologise for the trouble and encloses a teaspoon of real silver.",
            "success": "No more notes. Something sighs on the path, once.",
            "mild_success": "The notes stop, but your kettle is warm at odd hours.",
            "mild_failure": "It corrects your spelling and asks again.",
            "failure": "It underlines your sign and waits.",
            "critical_failure": "It comes in to discuss the sign.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+XS",
                "happiness": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
