# The Lost Property Cupboard

EVENT = {
    "id": "school_lost_property",
    "stages": ["teen"],
    "title": "The Lost Property Cupboard",
    "description": (
        "You've lost your PE kit, so you open the lost property cupboard. It "
        "goes back further than the building does. Much further.\n\n"
        "Somewhere in the dark you can hear a radio playing, and something "
        "that sounds like a lot of lost socks having a meeting."
    ),
    "options": [
        {
            "label": "Go in deep",
            "description": "Your PE kit is in there somewhere.",
            "critical_success": "You find your PE kit, a pound coin, a lost dog and a teacher who went missing in 1987. Everyone is thrilled.",
            "success": "After an hour you come out with your kit and a very nice scarf.",
            "mild_success": "You find someone else's PE kit. It fits. Mostly.",
            "mild_failure": "You get lost for a whole afternoon and come out through the canteen freezer.",
            "failure": "The socks capture you and you have to sit through their entire annual meeting.",
            "critical_failure": "You go too deep. The cupboard has a cupboard. That one has a cupboard. You are never quite found.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": "-L", "stress": "+M"},
            "deadly": "Lost forever in the lost property cupboard",
        },
        {
            "label": "Shout for your kit",
            "description": "It might come when it's called.",
            "critical_success": "Your PE kit comes running out, freshly washed and folded, and gives you a hug.",
            "success": "Your kit flops out at your feet, embarrassed. Reunited.",
            "mild_success": "One trainer hops out. The other is still thinking about it.",
            "mild_failure": "Three hundred odd socks come out instead and refuse to leave.",
            "failure": "Your voice echoes back in a lower, scarier voice. You don't shout again.",
            "critical_failure": "Something answers. It wants its own PE kit back, and it thinks you've got it.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_forgotten_pe_kit", "option": "face_the_lost_box"}
                        ]
                    },
                    "success": "Your kit flops out, along with that Lost Box shirt you once wore. It seems to have missed you.",
                    "mild_success": "The Lost Box shirt answers first. Your own kit follows, sulking.",
                    "failure": "Something shouts back your name, in the voice of a shirt that remembers being worn.",
                }
            ],
        },
        {
            "label": "Do PE in your pants",
            "description": "Close the cupboard. Some doors are best left shut.",
            "critical_success": "You commit so completely that it becomes a fashion. Half the school is doing PE in their pants by Friday.",
            "success": "Bold. Brave. You score a goal and nobody can say a thing.",
            "mild_success": "It's chilly, but you get through it with your dignity mostly intact.",
            "mild_failure": "It's the day of the school photo. You're on the front row.",
            "failure": "Someone films it. You are briefly known across three schools.",
            "critical_failure": "It's cross-country. In January. Through the nettle field.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Fill in a lost property form",
            "description": "There's a form for this. There's always a form.",
            "critical_success": "The form is processed instantly. Your kit arrives by special delivery, along with everything else you've ever lost.",
            "success": "Three days later, your kit is on your desk with a receipt.",
            "mild_success": "The form comes back asking for a second form.",
            "mild_failure": "Your form gets lost. In the lost property cupboard.",
            "failure": "The form office says your kit is 'pending' and will be for six to eight years.",
            "critical_failure": "The form is so complicated it gives you a nosebleed and you have to lie down in the nurse's office.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
