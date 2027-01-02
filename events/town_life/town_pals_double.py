EVENT = {
    "id": "town_pals_double",
    "title": "A Double Visit",
    "description": (
        "{pal_a} and {pal_b} arrive on your doorstep together with a flask and an opinion about your life."
    ),
    "conditions": {"town": {"pal": {"min": 1}}},
    "options": [
        {
            "label": "Hear them out",
            "description": "Put the kettle on.",
            "critical_success": "The advice is oddly perfect and you feel ten feet tall.",
            "success": "There's something in what they say.",
            "mild_success": "One of them makes a fair point.",
            "mild_failure": "They contradict each other for two hours.",
            "failure": "They decide you need reorganising and start with the cupboards.",
            "critical_failure": "They move your furniture, finish your biscuits and plan another visit.",
            "checks": {},
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Pretend to be out",
            "description": "Lie on the floor.",
            "critical_success": "They leave a cake on the step and never suspect.",
            "success": "They give up after one knock.",
            "mild_success": "They give up after four knocks.",
            "mild_failure": "One of them looks through the letterbox and you make eye contact.",
            "failure": "They wait. They brought chairs.",
            "critical_failure": "They think something terrible has happened and fetch a man with a ladder.",
            "checks": {},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": 15},
        },
    ],
}
