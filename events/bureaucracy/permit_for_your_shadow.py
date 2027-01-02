# A Permit for Your Shadow

EVENT = {
    "id": "admin_shadow_permit",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Permit for Your Shadow",
    "description": (
        "A clerk at the town hall slides a form across the counter. Anyone casting a shadow longer than two metres on a public pavement requires a Low Sun Permit, he explains, and yours has been measured at two metres and a bit.\n\n"
        "'It was a Tuesday,' he says, as if that explains it."
    ),
    "options": [
        {
            "label": "Apply for the permit",
            "description": "Pay the fee, fill the form, keep your shadow.",
            "critical_success": "The permit is approved and also covers your reflection, echo and any resemblance to your uncle. The clerk gives you a badge.",
            "success": "The permit is approved. You get a small card to show to anyone who looks suspiciously at your shadow.",
            "mild_success": "The permit is granted, but only for shadows between 10am and 2pm. After that you are on your own.",
            "mild_failure": "The permit is approved for the left half of your shadow only. You will have to stand to one side.",
            "failure": "The form is returned because you wrote your shadow's name as 'Dave'. The clerk says that name is already taken.",
            "critical_failure": "The permit comes with a fine for all the shadows you had before. It is a large fine, and you cannot argue with it.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S", "money": "-XS"},
            "money_lost": {"critical_failure": -150},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Argue it is the sun's fault",
            "description": "You only work here. The sun is the one making shadows.",
            "critical_success": "The clerk sighs and agrees. A fine is issued to the sun, which is posted on the roof, and you leave with a free pen.",
            "success": "Your argument is noted and passed upstairs. The clerk lets it slide, and he even looks relieved.",
            "mild_success": "The clerk says he cannot fine the sun, but he can fine you for pointing out the obvious.",
            "mild_failure": "The clerk asks for the sun's address. You do not have it, and he writes that down too.",
            "failure": "The clerk says the sun does not live here, so it is your fault. He gives you a long form about whose fault it is.",
            "critical_failure": "The clerk says blaming the sun is a separate offence. You leave with two forms and very mixed feelings.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"happiness": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_weather_petition"}]},
                    "success": "You mention your petition to the sky, which got forty thousand signatures. The clerk agrees the sun has caused trouble before.",
                    "failure": "The clerk has read your weather petition and says you've clearly been antagonising the sun. Liable.",
                },
            ],
        },
        {
            "label": "Only walk at noon",
            "description": "Shadows are shortest at midday. Plan your life around it.",
            "critical_success": "You master the art of midday walking. People start setting their watches by you, and the clerk gives a thumbs up.",
            "success": "You plan your week around the sun and stay shadowless. It is oddly peaceful, and you get some reading done.",
            "mild_success": "It mostly works, though you miss the bus twice and lose the evening to a nap.",
            "mild_failure": "A cloud passes and gives you a bonus shadow. You hide behind a postbox until it goes.",
            "failure": "You turn up at noon but your hat is the problem. The hat's shadow is a separate offence.",
            "critical_failure": "You spend a whole day in a doorway waiting for noon. The clerk is the one who walks past and wishes you a good afternoon.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Give the shadow to a friend",
            "description": "Give it away. Nobody is sure if that's allowed.",
            "critical_success": "A friend takes the shadow gladly. They say it suits them, and you feel a little lighter on the pavement.",
            "success": "The transfer form is accepted and your friend is now in charge. They send you a nice card with a shadow puppet on it.",
            "mild_success": "Your friend accepts the shadow, with some reluctance, and asks for a holiday card each year.",
            "mild_failure": "Your friend accepts the paperwork but asks where the shadow actually is. You say it is complicated.",
            "failure": "Your friend says no, because of all the forms and the way you asked. You are both a bit quiet at the pub.",
            "critical_failure": "The transfer goes wrong and you each end up with half a shadow. The clerk says this is worse than before.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Ask for a refund",
            "description": "You haven't got a shadow. You never needed this.",
            "critical_failure": "They send a man round to fit you with one, and you have to pay for it.",
            "failure": "No shadow, no records, no refund.",
            "mild_failure": "They offer vouchers.",
            "mild_success": "A small refund, but they're not happy about it.",
            "success": "Refunded in full, with apologies.",
            "critical_success": "Refunded for every year you've ever had, which is a great many.",
            "conditions": {
                "form": "vampire",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
