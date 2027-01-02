# Your Parents Are Getting Remarried

EVENT = {
    "id": "family_parents_remarry",
    "once": True,
    "stages": ["adult"],
    "title": "Your Parents Are Getting Remarried",
    "description": (
        "Your parents are getting remarried. To each other. Again. It's "
        "their fourth wedding. This time the theme is 'medieval' and the "
        "service will be led by their goose, who wears a small white collar and takes it very seriously.\n\n"
        "They'd like you to give them away. Both of them. To each other."
    ),
    "options": [
        {
            "label": "Do it properly",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_goose_crown"]},
                    "critical_success": "You wear the Goose King's crown with the armour. The goose bows, stays bowed and conducts the whole service from down there. It is the best of the four.",
                    "success": "The goose takes one look at your crown and behaves impeccably. Your parents are so happy, and slightly jealous of the hat.",
                    "failure": "The goose thinks your crown means you've come for his job. He bites you during the vows, from three angles.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_beaks_at_the_reception",
                                "option": "lay_them_extra_places",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The goose has heard how you treat geese at weddings, and behaves beautifully.",
                    "failure": "The goose expected a place at the top table. He bites you during the vows.",
                },
            ],
            "description": "Suit of armour. Full commitment.",
            "critical_success": "You give them away with such dignity that the goose honks three times, which is very lucky. Everyone weeps into their mead.",
            "success": "A lovely, ridiculous ceremony. Your parents are so happy, and the goose behaves.",
            "mild_success": "It's lovely, apart from the armour, which you can't get out of for two days.",
            "mild_failure": "You trip over your sword walking up the aisle. The goose takes it as a challenge.",
            "failure": "The goose bites you during the vows. It's in every photo, from three angles.",
            "critical_failure": "You give them away to the wrong people. The confusion lasts all through the reception.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"mild_failure": {"geese": "-1"}, "critical_success": {"geese": "+1"}},
        },
        {
            "label": "Object when the goose asks",
            "description": "'Does anyone know a reason...' Yes. Yes, you do.",
            "critical_success": "Your objection is so funny that the whole hall cheers. Your parents get married anyway and thank you for 'the best bit'.",
            "success": "You object on the grounds of 'too many weddings'. Everyone laughs, and the goose carries on.",
            "mild_success": "You object, but the goose overrules you with a single honk. Fair enough.",
            "mild_failure": "Nobody laughs. Your mum looks at you the way she did when you were nine.",
            "failure": "Your parents take it seriously and postpone. Now there will be a fifth wedding, and it's your fault.",
            "critical_failure": "The goose takes your objection personally and chases you out of the hall, down the road and up a tree.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Arrange a surprise jousting display",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_rons_postcard"}]},
                    "success": "Uncle Ron, once deputy mayor of a French village by mistake, opens the joust with a speech and a baguette for a lance. Your parents love it.",
                    "mild_failure": "Uncle Ron, who still thinks he's in charge, says the joust is closed for lunch. Pudding is closed too.",
                    "critical_failure": "You end up in the saddle yourself. The other knight is Uncle Ron, who says they take this very seriously in his village.",
                }
            ],
            "description": "It's medieval. Go big.",
            "critical_success": "The joust is breathtaking. Your dad, aged 70, wins on a borrowed pony. It's the best day of his life.",
            "success": "The joust is a huge hit and the guests talk about nothing else. Your parents love it.",
            "mild_success": "The jousters are two men from the pub on mobility scooters. It's surprisingly exciting.",
            "mild_failure": "The horse eats the wedding cake. The jousting is cancelled, and so is pudding.",
            "failure": "A lance goes into the bouncy castle. It deflates, with the vicar's goose inside.",
            "critical_failure": "You end up in the saddle yourself. The other knight is Uncle Ron, and he's taken it very seriously.",
            "checks": {"fitness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"money": "-M", "happiness": "+XL", "social": "+L"},
            "failure_effects": {"health": -25},
            "deadly": "Knocked off a horse by Uncle Ron at their parents' fourth wedding",
        },
        {
            "label": "Send a card and stay home",
            "description": "You've been to three already.",
            "critical_success": "Your card is so heartfelt that your parents frame it and read it out at the ceremony. Everyone cries. You're at home, in your slippers.",
            "success": "A quiet weekend in. Your parents send photos. The goose looks magnificent.",
            "mild_success": "You stay home but have to watch the whole thing on a video call. It's four hours long.",
            "mild_failure": "Your card arrives late, and it's a sympathy card. Wrong pile.",
            "failure": "Your parents are hurt and seat a cardboard cut-out of you at the top table.",
            "critical_failure": "They move the wedding to your house so you can't miss it. The goose takes your bed.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
    ],
}
