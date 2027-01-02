# The Cleaning Rota War

EVENT = {
    "id": "college_cleaning_rota_war",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Cleaning Rota War",
    "description": (
        "The kitchen of your shared student flat now has a cleaning rota (a list of who cleans when), with colours, signed in marker pen. Someone has underlined your name twice. Nobody has touched the sink since Thursday.\n\nA note on the fridge says 'WE NEED TO TALK'. It has a smiley face, which is worse."
    ),
    "options": [
        {
            "label": "Do the sink at once",
            "description": "Clean so well that they can't complain.",
            "critical_success": "The sink sparkles so much that your flatmates applaud. One writes you a thank-you note, with a drawing.",
            "success": "You scrub it all and the flat's mood lifts. Someone makes you tea.",
            "mild_success": "The sink is clean, but you notice a worse corner beyond it.",
            "mild_failure": "You clean the sink and the hob, and find something old in the oven.",
            "failure": "You use the wrong sponge. It was someone's 'special sponge' and there is a row.",
            "critical_failure": "You unblock the plug and release a smell that closes the kitchen for a day.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Write your own rota",
            "description": "A better one, with a bigger font.",
            "critical_success": "Your rota is so clear and fair that the flat adopts it at once. You are named 'Rota Chair'.",
            "success": "People like the pictures on your rota and mostly follow it.",
            "mild_success": "Your rota is used for a week, then covered by a pizza menu.",
            "mild_failure": "Your rota has a mistake, and gives everyone two jobs on Tuesday.",
            "failure": "Two rotas now cover the wall, and the flat splits into two sides.",
            "critical_failure": "Your rota gives you no jobs at all. Your flatmates put you on trial in the hallway.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "college_flat_group_chat_name"}]},
                    "success": "You post it in the group chat, with the chat name that was so hard to agree. Peace comes after seventy-one messages, mostly thumbs up.",
                    "failure": "The rota war spills into the group chat, which is renamed twice before lunch.",
                },
            ],
        },
        {
            "label": "Hold a flat meeting",
            "description": "With biscuits.",
            "critical_success": "Everyone talks honestly, and the biscuits help. The flat has never been closer.",
            "success": "You agree on a plan and shake hands. Some of it is even kept.",
            "mild_success": "The meeting runs two hours, and the rota is not discussed.",
            "mild_failure": "The meeting turns into an argument about the thermostat.",
            "failure": "Someone cries, someone leaves, and the biscuits are all gone.",
            "critical_failure": "The meeting is recorded by a flatmate 'for fairness'. The recording is played at the next one.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+XS"},
        },
        {
            "label": "Eat out for a week",
            "description": "Avoid the kitchen altogether.",
            "critical_success": "You discover a cheap, brilliant café and make friends with the owner. The sink can wait.",
            "success": "You eat well and out of sight. The rota dies of neglect.",
            "mild_success": "You eat out, and nobody notices you've left the kitchen alone.",
            "mild_failure": "The café is closed on Mondays. You eat crackers.",
            "failure": "Your flatmates notice, and now the rota has a new line for you.",
            "critical_failure": "You come back to find the sink has been decorated, in your honour, with all the dishes.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
