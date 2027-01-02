# The Dentist Who Only Opens After Dark

EVENT = {
    "id": "super_night_dentist",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Dentist Who Only Opens After Dark",
    "description": 'The only dentist with appointments this month opens at sunset and closes at dawn. Dr Mournington has very pale skin, very sharp teeth and no mirrors in the waiting room.\n\n"Just a check-up," he purrs. "And perhaps a quick blood test. For science."',
    "options": [
        {
            "label": "Have the full check-up",
            "description": "You've put it off long enough.",
            "critical_success": 'Your teeth have never been better. Dr Mournington says you have "a delicious smile" and doesn\'t charge you.',
            "success": "A perfect check-up. You feel a little woozy afterwards, but your teeth gleam.",
            "mild_success": "Two fillings and a lecture on garlic breath. You leave a bit pale but cavity-free.",
            "mild_failure": "He spends a long time on your neck for a dental appointment. You feel faint for days.",
            "failure": "You wake up in the car park at dawn with two small holes in your neck and an invoice.",
            "critical_failure": "The check-up goes on all night. The nurse never finds out what you were checked for.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "money_lost": {"failure": "-XS"},
            "effects": {"health": "+L", "happiness": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Went for a check-up at a dentist that only opened after dusk",
        },
        {
            "text_variants": [
                {
                    "conditions": {"rep": {"vampires": {"min": 3}}},
                    "success": "He looks hurt. 'I thought we were friends,' he says, and bravely cleans your teeth while standing as far away as he can.",
                    "failure": "All the other vampires will hear that you brought garlic. He does the whole check-up in silence, in a gas mask.",
                }
            ],
            "label": "Bring garlic bread",
            "description": "As a snack. Definitely as a snack.",
            "critical_success": "Dr Mournington flees through the window. The nurse, who is not a vampire, fixes your teeth for free and thanks you.",
            "success": "He keeps a polite distance and does a quick, nervous clean. Very professional.",
            "mild_success": "He sneezes all through the appointment. Your teeth are fine, if a bit sneezed on.",
            "mild_failure": "He makes you leave the garlic bread at reception. The receptionist eats it. She seems disappointed it's not a person.",
            "failure": "He puts on a gas mask and does the whole check-up from across the room with a very long drill.",
            "critical_failure": "It turns out he loves garlic bread. He eats it, then you, a bit.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+S", "stress": "-M"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["was_vampire"], "form": ["human"]},
                    "success": "'You've had the fangs yourself,' he says, peering in. 'I can see where they were.' A lovely, professional, clean.",
                    "failure": "'And you gave them up,' he sniffs. 'We don't treat quitters after midnight.'",
                }
            ],
            "label": "Ask if he's a vampire",
            "description": "Directly. Politely.",
            "critical_success": "He admits it, laughs, and gives you a lifetime of free appointments for being the first patient honest enough to ask.",
            "success": 'He says "Of course not" in the most vampire voice you\'ve ever heard, then gives you a lovely clean.',
            "mild_success": "He changes the subject to flossing. You never get an answer, but you do floss more.",
            "mild_failure": "He's deeply offended and charges you double. Vampires are touchy about labels.",
            "failure": "He bans you from the practice. You have to go to the dentist two towns over, who is a werewolf.",
            "critical_failure": 'He says "Would you like to find out?" and you leave so fast you forget a shoe.',
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-XS", "mild_failure": "-S"},
            "effects": {"social": "+S", "happiness": "+S"},
            "sets": {"rep": {"vampires": "+1"}},
        },
        {
            "label": "Just brush more",
            "description": "Cancel the appointment. Buy a better toothbrush.",
            "critical_success": "You brush so well that your next check-up, years later, is with an ordinary daytime dentist who cries with joy at your back teeth.",
            "success": "Your teeth are fine. You're fine. Everyone's fine.",
            "mild_success": "You brush harder and your gums get a bit sore. Still, no vampire.",
            "mild_failure": "You brush a lot but forget to floss. Small win, small loss.",
            "failure": "You get toothache anyway and spend a week chewing on one side.",
            "critical_failure": "Your toothache is so bad you end up booking Dr Mournington's last slot. At midnight. On a full moon.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "health": "+XS"},
        },
        {
            "label": "Say you're friends with the family",
            "description": "The vampires do think well of you.",
            "critical_success": "He bows low. No blood test, no charge and a lifetime of polishing, by appointment after dusk.",
            "success": "'Any friend of the family,' he says, and does a perfect, bite-free check-up.",
            "mild_success": "He's polite, but keeps eyeing your neck out of habit.",
            "mild_failure": "He asks which family. You guess, and you're nearly right.",
            "failure": "You name a vampire he owes money to.",
            "critical_failure": "He rings them. They've never heard of you. You leave by the window.",
            "conditions": {
                "rep": {
                    "vampires": {
                        "min": 3,
                    },
                },
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "health": "+M",
                "stress": "-S",
            },
        },
        {
            "label": "Show him the silver card",
            "description": "From the gentleman in the fog.",
            "critical_success": "He goes even paler. Free dentistry for life, a warm blanket and a lift home.",
            "success": "He reads it, bows and gives you the gentlest check-up of your life. No needles. No necks.",
            "mild_success": "He accepts it, but not happily, and hurries the polish.",
            "mild_failure": "He says the card is for a different sort of favour.",
            "failure": "He says it expired in 1890.",
            "critical_failure": "The card was for one favour, and he says you've just asked to be drunk from. Politely, he obliges.",
            "conditions": {
                "happened": [
                    {
                        "event": "wx_pea_souper",
                        "option": "invite_the_fog_in",
                        "outcome": "critical_success",
                    }
                ]
            },
            "effects": {"health": "+M", "stress": "-M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Say Lady Sallow sent you",
            "key": "member_say_lady_sallow_sent_you",
            "description": "People who work in her house get proper treatment.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "He leaps up, gives you the good chair and whitens your teeth for nothing, with a gift bag.",
            "success": "'Why didn't you say?' A gentle, thorough check-up, and both eyes kept firmly off your neck.",
            "mild_success": "He's very formal, and asks you twice to remember him to her ladyship.",
            "mild_failure": "He asks you to take her bill back with you. It's from 1928.",
            "failure": "Lady Sallow once bit him at a dinner. He takes his anger out on your back teeth.",
            "critical_failure": "He insists on sending her a sample of you, with his compliments.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
    ],
}
