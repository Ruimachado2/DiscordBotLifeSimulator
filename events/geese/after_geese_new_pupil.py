# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_new_pupil [geese/new_pupil.py]: copy_its_homework on a loss (in 2 to 8 days)
# May book:
#   then_geese_new_pupil [geese/then_geese_new_pupil.py]: win_it_round_with_snacks on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_new_pupil, when "copy_its_homework" went badly.

EVENT = {
    "id": "after_geese_new_pupil",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_new_pupil",
        "option": "copy_its_homework",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Paired With the Goose",
    "description": "Copying the new goose's homework did not go to plan. Your teacher's answer is to make you **partners for the big project**, so that you might learn something.",
    "options": [
        {
            "label": "Do your fair share",
            "description": "Properly, this time.",
            "critical_success": "Your half is so good that the goose salutes you, and you both get top marks.",
            "success": "A solid joint effort. The goose is satisfied.",
            "mild_success": "You pass, and the goose only redid some of your part.",
            "mild_failure": "Your share is good but late, and the goose is not happy about it.",
            "failure": "You lose your half on the bus.",
            "critical_failure": "Your half is so poor that the goose hands in its own with your name crossed out.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {"critical_success": {"geese": "+1"}},
        },
        {
            "label": "Win it round with snacks",
            "description": "A shared packet of something.",
            "critical_success": "You become firm friends and it lets you in on its note-taking secrets.",
            "success": "It warms to you, and the project goes really well.",
            "mild_success": "It takes the snacks and remains a bit formal.",
            "mild_failure": "You bring bread. It has opinions about the brand.",
            "failure": "It eats your notes along with the snack.",
            "critical_failure": "It reports you for bribery, with the crumbs as evidence.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "checks": {"social": 1},
            "standing": {"success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Ask to swap partners",
            "description": "Anyone but that one.",
            "critical_success": "The teacher agrees, and your new partner is brilliant and brings biscuits.",
            "success": "You swap, and everyone is happier.",
            "mild_success": "You swap for somebody who does nothing at all.",
            "mild_failure": "The request is refused in front of the goose.",
            "failure": "You're moved to a desk next to two geese.",
            "critical_failure": "The goose takes it as a grave insult and stares at you all term.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
    ],
}
