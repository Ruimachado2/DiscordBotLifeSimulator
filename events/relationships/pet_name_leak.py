# The Pet Name Leak

EVENT = {
    "id": "rel_pet_name_leak",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"flags": ["has_job"], "partner": ["dating", "married"]},
    "title": "The Pet Name Leak",
    "description": (
        "{partner} calls you 'Snugglebum Pie'. It is a private thing. "
        "Then, at the quarterly meeting at work, your phone lights up on "
        "the big screen: 'Missing you, Snugglebum Pie xx'.\n\n"
        "The whole room has read it. Your boss, who has never been seen to smile, "
        "tilts her head slowly."
    ),
    "options": [
        {
            "label": "Own it",
            "description": "Yes. That is my name. Proudly.",
            "critical_success": "You stand up and bow. The room roars. By Friday the office has a Snugglebum Pie bake sale, and your boss orders a double slice.",
            "success": "Your confidence wins them over. People stop smirking and one colleague asks how to get a nickname like it.",
            "mild_success": "People are polite about it, but someone makes a tiny pie out of paper and leaves it on your desk.",
            "mild_failure": "You claim it is ironic. Nobody believes you, and someone starts calling you Pie.",
            "failure": "You say 'Snugglebum Pie' out loud, forgetting that you were trying to deny it. The silence is heavy.",
            "critical_failure": "The nickname goes round the company newsletter, then the rival company's newsletter, then a regional trade journal.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Claim it's a work code word",
            "description": "It refers to the Henderson account.",
            "critical_success": "Your boss nods slowly and says that every good team has a 'Snugglebum Pie'. You never find out what that means, but you are given a raise.",
            "success": "The room accepts the explanation, and you are a little more mysterious than you were. A colleague asks for the Henderson file.",
            "mild_success": "Mostly believed. One person asks how the Pie is doing, a week later, and winks.",
            "mild_failure": "You are asked to present on the Henderson account the following week. It does not exist.",
            "failure": "Someone asks which Henderson, and you invent three. They all have names, and you have to remember them.",
            "critical_failure": "The real Henderson account manager hears about it and reaches out, delighted to be called Snugglebum Pie. You can't shake him off.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "social": "+XS"},
            "critical_success_sets": {"income": "+2"},
        },
        {
            "label": "Tell {partner} to stop",
            "description": "A firm, private word that evening.",
            "critical_success": "{partner} apologises sweetly and finds you a new name that is much better, and secret. You both feel closer afterwards.",
            "success": "{partner} agrees to stop texting you in the daytime. You feel safe and, oddly, a little sad.",
            "mild_success": "{partner} sulks a bit, then switches to 'Pie' only. It is a cautious compromise.",
            "mild_failure": "{partner} is hurt and says you were 'embarrassed' of them. You spend an hour proving otherwise.",
            "failure": "{partner} replies with eleven new nicknames, one of them even worse. You've created a monster.",
            "critical_failure": "{partner} stops speaking to you for two days, then sends a very formal email to your work address, signed 'Snugglebum Pie's ex'.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "-XS"},
        },
        {
            "label": "Reply to the whole office with a pie emoji",
            "description": "Maximum chaos.",
            "critical_success": "The emoji spreads, the office loves it, and by the end of the week every email in the building ends with a pie. HR holds a pie day.",
            "success": "People laugh, you laugh, and the story goes round as a happy one. {partner} is thrilled at the fame.",
            "mild_success": "Half the room laughs and half is very confused. Neither half is angry, which is a win.",
            "mild_failure": "The emoji is taken as a threat to somebody's lunch. You have to explain it to the people who run the building.",
            "failure": "You hit 'Reply All' with an entire paragraph about Snugglebum Pie by mistake. You can't recall it.",
            "critical_failure": "You are called to HR for 'unprofessional pastry communication'. The form has a tick box for pies.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S"},
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+S"},
        },
    ],
}
