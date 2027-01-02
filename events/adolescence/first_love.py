# First Love

EVENT = {
    "id": "first_love",
    "stages": ["teen", "young_adult"],
    "title": "First Love",
    "conditions": {"partner": "single"},
    "description": (
        "You've been texting someone for weeks. Late-night messages, private jokes, everything. Tonight they finally ask: 'Want to go out this weekend?'\n\nYour heart is beating fast."
    ),
    "options": [
        {
            "label": "Say yes right away",
            "description": "Don't pretend. You like them.",
            "critical_success": "The date is so perfect that strangers in the café clap. You walk home grinning and straight into a lamp post. Worth it.",
            "success": "The date is perfect. You can't stop smiling for days.",
            "mild_success": "The date goes well, apart from the bit where you called them by the wrong name. They found it funny. Mostly.",
            "mild_failure": "The date is fine but flat. You agree to 'do it again sometime', which you both know means never.",
            "failure": "The date is awkward and slowly you both stop texting.",
            "critical_failure": "You spill a milkshake on them, laugh at the wrong moment and get hiccups for an hour. They change their number.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+S", "stress": "+XS"},
            "sets": {"partner": "dating"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "adolescence_borrowed_hoodie"}],
                        "not_happened": [
                            {
                                "event": "adolescence_borrowed_hoodie",
                                "option": "keep_wearing_it_and_say_nothing",
                            },
                            {
                                "event": "adolescence_borrowed_hoodie",
                                "option": "pretend_you_ve_never_seen_it",
                            },
                        ],
                    },
                    "success": "It's the person whose hoodie you borrowed. The date is perfect, and this time they lend it you on purpose.",
                    "mild_success": "It's the hoodie lender. It's lovely, though they do keep glancing at your sleeves.",
                    "failure": "It's the hoodie lender, and the evening turns into a long talk about what happened to the drawstring. The texting slowly fizzles out.",
                }
            ],
        },
        {
            "label": "Act relaxed",
            "key": "play_it_cool",
            "description": 'Wait an hour, then reply "sure, why not".',
            "critical_success": "Your reply sounds so relaxed and confident that they spend all week trying to impress you. You feel like a film star.",
            "success": "Your relaxed reply works. They seem even more interested.",
            "mild_success": "It works, but now they're acting relaxed too. For three days neither of you will send more than an emoji.",
            "mild_failure": "They take just as long to reply to you, and the weekend plan quietly falls through.",
            "failure": "They think you're not interested and ask someone else.",
            "critical_failure": "You wait an hour, then send 'sure, why not' to your dentist by mistake. Your crush goes out with someone else.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Ask your friends for advice",
            "description": "Screenshot the chat to the group.",
            "critical_success": "Your friends plan everything down to the playlist. The date is flawless and the group chat celebrates for days.",
            "success": "Your friends cheer you on and help you plan the perfect date.",
            "mild_success": "The advice helps, though your friends turn up 'by coincidence' at the same cinema and wave all through the film.",
            "mild_failure": "Your friends give you six conflicting plans. You turn up confused and the date never quite gets going.",
            "failure": "Your friends tease you so much that you get too scared to go.",
            "critical_failure": "A friend accidentally forwards the screenshots to your crush, who reads all 200 of your messages about them.",
            "conditions": {"social": {"min": 40}},
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M", "stress": "-XS"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Say no",
            "description": "You're not ready for a relationship.",
            "critical_success": "They take it so well that you become best friends, and they thank you for the most honest conversation of their life.",
            "success": "They understand, and you stay good friends.",
            "mild_success": "They're fine about it, though there's an awkward week of nodding at each other in corridors.",
            "mild_failure": "They say they understand, then go quiet for a month. Things are polite, but not quite the same.",
            "failure": "Things get weird between you and you lose a friend.",
            "critical_failure": "They post a long, sad song about you online. Everyone you know takes their side, including your own cousin.",
            "critical_success_sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "They take it so well that you become firm friends. {friend} stays your best friend, and takes some convincing.",
                }
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
        },
    ],
}
