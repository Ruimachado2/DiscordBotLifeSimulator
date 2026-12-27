# The Narrator's Armchair

EVENT = {
    "id": "play_senior_narrator",
    "stages": [
        "senior",
    ],
    "title": "The Narrator's Armchair",
    "description": "The society wants a narrator: someone with gravitas who can sit in an armchair for two hours. All eyes have turned to you.",
    "options": [
        {
            "label": "Accept the armchair",
            "description": "You were born for this.",
            "critical_success": "Your voice fills the hut and people come from three villages to be narrated at.",
            "success": "Warm, clear and only one page turned twice.",
            "mild_success": "A good performance with a short doze in act two.",
            "mild_failure": "The doze is longer and audible.",
            "failure": "You read the wrong play with tremendous conviction.",
            "critical_failure": "The armchair claims you. They lock up with you still in it and the spotlight on.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
        },
        {
            "label": "Demand a walking part",
            "description": "You're not furniture yet.",
            "critical_success": "You steal the show with a tap routine nobody knew you had.",
            "success": "You do the whole thing on your feet and feel forty again.",
            "mild_success": "You manage most of it standing.",
            "mild_failure": "Your knee has its own lines, loudly.",
            "failure": "You trip on the armchair you refused.",
            "critical_failure": "You trip on the armchair, the rug and the cellist, in order.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "failure_effects": {
                "health": "-M",
            },
        },
        {
            "label": "Coach the youngsters instead",
            "description": "Pass it on.",
            "critical_success": "One of your pupils says you're why they'll go on the stage. You pretend to have something in your eye.",
            "success": "The young ones improve no end and bring you biscuits.",
            "mild_success": "Two of them listen.",
            "mild_failure": "They correct your pronunciation.",
            "failure": "They call your methods 'vintage'.",
            "critical_failure": "You demonstrate a stage faint and nobody can tell if you mean it, so they call everyone.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
    ],
}
