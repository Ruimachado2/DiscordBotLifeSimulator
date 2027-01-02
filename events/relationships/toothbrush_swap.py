# The Toothbrush Swap

EVENT = {
    "id": "rel_toothbrush_swap",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Toothbrush Swap",
    "description": (
        "Two identical green toothbrushes sit in the same pot. This morning "
        "you realised you have no idea which is yours.\n\n"
        "{partner} says it is obviously the left one. {partner} also said the "
        "left one was theirs last week."
    ),
    "options": [
        {
            "label": "Mark yours with a little sticker",
            "description": "Small, tidy and long overdue.",
            "critical_success": "You use a tiny star sticker, and {partner} makes a matching moon one. It becomes your sweetest private joke.",
            "success": "The sticker works. {partner} adds their own initials, and the matter is closed for ever.",
            "mild_success": "The sticker peels off in the shower. You swap to a nail-varnish dot that works well enough.",
            "mild_failure": "The sticker sticks, but to the wrong brush. {partner} is not apologetic.",
            "failure": "You both stick a sticker on the same brush and have a long argument about whose was first.",
            "critical_failure": "The stickers fall off and spend the whole day on {partner}'s forehead, at a wedding. Nobody asks.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Buy a different colour",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rel_wifi_name_war", "within_days": 30}]},
                    "success": "A blue brush for you, a green one for {partner}. They rename the Wi-Fi 'Blue Is Fine'.",
                    "failure": "The new brush is green too. The Wi-Fi is now called 'Whose Is This'.",
                }
            ],
            "description": "A big step, but it works.",
            "critical_success": "You buy a set of six in rainbow colours. {partner} picks purple and you pick orange. You have never felt so organised.",
            "success": "A blue brush for you, a green one for {partner}. Simple, and somehow thrilling.",
            "mild_success": "You buy a red one. {partner} says it looks like a lipstick and uses it anyway.",
            "mild_failure": "The new brush is far too hard. Your gums complain all week.",
            "failure": "The new brush is the same green as the old two. Now you can't tell any of the three apart.",
            "critical_failure": "The new brush has a built-in song. {partner} hears it at 6am, and not kindly.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "money_lost": {
                "critical_failure": "-XS",
                "failure": "-XS",
                "mild_failure": "-XS",
                "mild_success": "-XS",
                "success": "-XS",
                "critical_success": "-XS",
            },
        },
        {
            "label": "Say nothing and carry on",
            "description": "Whatever happens, happens.",
            "critical_success": "You discover that you have always shared one happily, and nothing terrible has come of it. You decide never to bring it up again.",
            "success": "You use the left one. {partner} uses the right. Life goes on much as before.",
            "mild_success": "You are fairly sure you used the right one. You feel a bit odd about it all day.",
            "mild_failure": "You wonder about it all morning, and a small cloud settles over the day.",
            "failure": "{partner} announces at breakfast that they have found your brush in the wrong pot. The silence is thick.",
            "critical_failure": "You find out in front of the dentist that you have used {partner}'s brush for a year. The hygienist faints.",
            "checks": {"health": 1},
            "effects": {"happiness": "+XS", "health": "+XS"},
        },
        {
            "label": "Hold a formal hearing",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "rel_side_of_bed_swap", "within_days": 30}]
                    },
                    "success": "{partner} says they had the left side of the bed first, so the left side is theirs. You both get new brushes, which is what you wanted.",
                    "failure": "The hearing turns into an argument about the side of the bed as well. It will last for years.",
                }
            ],
            "description": "Two witnesses: the toothpaste and the mirror.",
            "critical_success": "The hearing is a great success for you both. You end up laughing and brush your teeth together with matching chairs.",
            "success": "{partner} wins because of one tiny rule, but you both get new brushes, which is what you wanted.",
            "mild_success": "You agree to alternate days. It takes a week to remember which day is which.",
            "mild_failure": "The hearing goes on too long, and you agree that the mirror takes sides.",
            "failure": "{partner} asks for a second hearing, and it goes on for a month with no end in sight.",
            "critical_failure": "The case collapses when someone finds a third brush in the cupboard. It is no one's and it is hairy.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
        {
            "label": "Ask {child}",
            "description": "Children notice everything.",
            "critical_success": "{child} identifies both brushes, your mug, and three other things you'd lost. You are in awe.",
            "success": "{child} points at the left one without looking up. It's good enough for both of you.",
            "mild_success": "{child} says it's the left one, if you pay fifty pence.",
            "mild_failure": "{child} says they're both theirs now.",
            "failure": "{child} reveals one of them has been used to clean a trainer.",
            "critical_failure": "{child} reveals which one went down the toilet, and when.",
            "conditions": {
                "children": {"min": 1},
                # Old enough to talk.
                "not_happened": [
                    {
                        "event": "rel_baby_question",
                        "option": "let_s_have_a_baby",
                        "outcome": "win",
                        "within_days": 25,
                    },
                    {"event": "rel_surprise_twins", "within_days": 25},
                ],
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
