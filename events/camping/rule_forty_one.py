# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   camp_rules_review [camping/rules_review.py]: appeal on a win (in 3 days)
# --- End of story links ---

# Rule Forty-One

EVENT = {
    "id": "camp_rule_forty_one",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Rule Forty-One",
    "description": "The campsite has forty-one rules, laminated. Rule forty-one says no laughter after nine o'clock. It is five past nine and something was very funny.",
    "options": [
        {
            "label": "Appeal to the warden",
            "description": "Surely even he can see this is silly.",
            "critical_success": "You argue so beautifully that he wipes away a tear and calls an urgent meeting about the rules, with you as the special guest.",
            "success": "He hears you out, strokes his lanyard and agrees to look at rule forty-one again.",
            "mild_success": "He says he'll add it to the list for the next meeting, after bins.",
            "mild_failure": "He points at rule twenty-three, no appealing, and writes your pitch number down.",
            "failure": "You're given a written warning, on a laminated card, to keep.",
            "critical_failure": "You giggle halfway through your own appeal. You're moved to the naughty pitch beside the chemical toilets.",
            "key": "appeal",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["elected_councillor"],
                    },
                    "success": "You mention, lightly, that you're a councillor. He strokes his lanyard and agrees to look at rule forty-one again.",
                    "failure": "You mention you're a councillor. He says the council has no power here, and hands you a laminated warning.",
                },
            ],
        },
        {
            "label": "Laugh very quietly",
            "description": "Shoulders only.",
            "critical_success": "You master completely silent laughter, a skill you will use at funerals for the rest of your days.",
            "success": "Not a squeak escapes. The warden shines his torch at you and finds nothing.",
            "mild_success": "One snort gets out, but he blames a hedgehog.",
            "mild_failure": "The silent laughing goes on so long you pull something in your neck.",
            "failure": "It all comes out at once, as loud as a goose in a tunnel. Lights go on across the field.",
            "critical_failure": "You laugh until you're fined for it, then laugh at the fine, and are fined again.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Lead a midnight giggle",
            "description": "They can't punish the whole field.",
            "critical_success": "The whole field joins in. The warden cracks, then howls, and rule forty-one is never mentioned again.",
            "success": "Twelve tents laugh with you. By morning you're a sort of folk hero.",
            "mild_success": "A few tents join in. The others shush you, but half-heartedly.",
            "mild_failure": "Only one person joins in, and he has a terrible laugh.",
            "failure": "Everyone else goes quiet at once, leaving you laughing alone into the warden's torch.",
            "critical_failure": "Your plan fails. You're taken to the gate at midnight in your pyjamas.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "conditions": {
                "personality": {
                    "daring": {
                        "min": 1,
                    },
                },
            },
            "sets": {
                "flags": ["mood_smug"],
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Go to bed",
            "description": "Nothing is funny in a sleeping bag.",
            "critical_success": "You sleep twelve glorious hours and wake to a certificate for Best Behaved Camper.",
            "success": "A proper night's sleep. Whoever was laughing gets written up, and it isn't you.",
            "mild_success": "You sleep, apart from one chuckle at about two.",
            "mild_failure": "You lie awake thinking of the funny thing, shaking.",
            "failure": "A tree root has been waiting all day for your back.",
            "critical_failure": "You laugh in your sleep. The warden writes it down as proof.",
            "difficulty": "easy",
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
        },
    ],
}
