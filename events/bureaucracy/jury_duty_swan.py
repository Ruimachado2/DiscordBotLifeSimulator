# The Crown Versus the Swan

EVENT = {
    "id": "admin_jury_duty_swan",
    "title": "The Crown Versus the Swan",
    "description": (
        "You've been called for jury duty. The defendant is a swan, "
        "accused of stealing a whole picnic from a bowls club, including "
        "the hamper.\n\n"
        "The swan sits in the dock, wearing a tiny wig, staring at each "
        "member of the jury in turn. It has hired an excellent lawyer."
    ),
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Weigh the evidence carefully",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_caught"]},
                    "success": "You've been where the swan is now, over a marrow. You lead the jury to a fair verdict and the judge praises your wisdom.",
                    "failure": "The swan's lawyer has done some digging and mentions the Golden Marrow. The jury falls apart and the swan looks straight at you on the way out.",
                },
                {
                    "conditions": {"flags": ["heist_pulled_off"]},
                    "success": "Speaking as someone who has, hypothetically, moved a large item past an old man in a deckchair, you spot the flaw at once. The judge praises your common sense.",
                    "mild_success": "You lead the jury most of the way, careful not to sound too well informed about theft. A fair verdict, more or less.",
                },
            ],
            "description": "Courts are meant to be fair. The swan is watching you.",
            "critical_success": "Your brilliant final speech solves the case: it was the geese. The judge thanks you personally, and the swan bows.",
            "success": "You lead the jury to a fair verdict. The judge praises your common sense.",
            "mild_success": "You reach a verdict, though the jury spent most of the time arguing about lunch.",
            "mild_failure": "The trial goes on for six weeks. You miss your holiday and two birthdays.",
            "failure": "The jury can't decide, so the swan is released. It looks straight at you on the way out.",
            "critical_failure": "You're accused of being rude to the court for laughing at the wig. The swan's lawyer makes sure you're punished.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "happiness": "+S", "stress": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Cross-examine the swan yourself",
            "description": "Jurors aren't meant to. You have questions.",
            "critical_success": "The swan cracks under your questions and confesses with a single honk. You're made an honorary judge.",
            "success": "Your questions are so sharp that the swan's lawyer asks for a break. The case is won.",
            "mild_success": "The judge lets you ask one question. It's a good one. The swan blinks.",
            "mild_failure": "The judge tells you to sit down. The swan hisses at you as you do.",
            "failure": "The swan leaps out of the dock and lays into you in front of the whole court. You lose a fight to the defendant.",
            "critical_failure": "The swan breaks your arm with one wing, then the other one, then a bit of your pride.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Asked a swan hard questions with no lawyer to protect them",
        },
        {
            "label": "Vote with whoever has snacks",
            "description": "Juror number four has a big tin of toffees.",
            "critical_success": "Juror four's toffees bring the whole jury together. You reach a fair verdict and make eleven lifelong friends.",
            "success": "You side with the toffees. The verdict seems right and the toffees are excellent.",
            "mild_success": "The toffees run out before the verdict. You stick with them out of loyalty.",
            "mild_failure": "The toffees were bought with the swan's stolen picnic money. Awkward.",
            "failure": "A toffee pulls out a filling. You have to go to the dentist during the judge's final speech.",
            "critical_failure": "The swan's lawyer argues the toffees were a bribe. You're now on trial. The swan is on your jury.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "money_lost": {"failure": "-XS"},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Try to get out of jury duty",
            "description": "Claim you're biased against birds.",
            "critical_success": "You're excused so politely that the court sends you a thank-you card and a voucher for the café.",
            "success": "The judge excuses you. You spend the day in the park, avoiding swans.",
            "mild_success": "You're excused, but only after a long lecture about civic duty.",
            "mild_failure": "The judge says everyone is biased against birds and keeps you on.",
            "failure": "You're made leader of the jury. Everyone looks to you for answers. You have none.",
            "critical_failure": "The swan hears you say you're biased against birds. It takes it personally. It knows where you live.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Listen to what the swan is thinking",
            "description": "You'll know who did it. Explaining how is the hard part.",
            "critical_failure": "You answer a thought out loud and are arrested for being rude to the court.",
            "failure": "Swans think mostly about bread.",
            "mild_failure": "You know who did it and nobody believes why.",
            "mild_success": "You nudge the jury the right way.",
            "success": "You ask exactly the right question and it all comes out.",
            "critical_success": "The real culprit confesses to your face. The judge asks for your lottery numbers.",
            "conditions": {
                "flags": ["mut_telepathy"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
