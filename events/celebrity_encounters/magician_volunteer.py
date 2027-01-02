# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_flint_wants_the_trick [celebrity_encounters/flint_wants_the_trick.py]: do_a_better_trick_than_him on high success (in 4 to 14 days)
# --- End of story links ---

# A Volunteer From the Audience

EVENT = {
    "id": "celeb_magician_volunteer",
    "title": "A Volunteer From the Audience",
    "description": (
        "You're at a show by the Dazzling Montgomery Flint, the most famous "
        "stage magician in the country, when his spotlight lands on you.\n\n"
        "'You, madam or sir! Come up here!' He's holding a saw. His "
        "assistant is holding a fire extinguisher. Neither of them is "
        "smiling quite enough."
    ),
    "stages": ["teen", "young_adult", "adult"],
    "options": [
        {
            "label": "Get sawn in half",
            "description": "It's a classic for a reason.",
            "critical_success": "Both halves of you wave to the crowd at the same time. Everyone stands and claps, and you're asked to go on tour.",
            "success": "The saw goes through, you come out in one piece, and the theatre cheers. Montgomery whispers 'thank goodness' a bit too loudly.",
            "mild_success": "You come out whole, but your top half is facing the wrong way for a full minute. It sorts itself out by the interval.",
            "mild_failure": "The box jams halfway. You spend the second act sticking out of it while Montgomery does card tricks around you.",
            "failure": "He forgets which end is which. You go home with a nasty gash and a free programme.",
            "critical_failure": "Montgomery reads the instructions for the first time, mid-saw, and goes very pale. The ambulance crew get front-row seats.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Sawn in half by a magician who'd forgotten the second half of the trick",
        },
        {
            "label": "Pick a card, any card",
            "description": "The safe trick. Probably.",
            "critical_success": "You pick a card and it turns out to be a winning lottery ticket. Montgomery looks as surprised as you are.",
            "success": "He guesses your card, the crowd cheers, and you get to keep a rabbit-shaped balloon.",
            "mild_success": "He guesses the wrong card, but so confidently that everyone claps anyway.",
            "mild_failure": "The card you pick is blank. Montgomery stares at it, then at you, as if this is your fault.",
            "failure": "The card is the ace of spiders. Real spiders. They run up your sleeve and stay there for the rest of the show.",
            "critical_failure": "Your card vanishes and so does your wallet. Neither reappears. Montgomery insists that wasn't part of the act.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "critical_success_effects": {"money": 500},
            "money_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "celeb_flint_wants_the_trick",
                                "option": "join_his_act",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'My old double bill!' He guesses your card, the crowd cheers and you keep a "
                    "rabbit-shaped balloon.",
                    "failure": "'You know how this one goes,' he whispers. You don't. Real spiders pour up "
                    "your sleeve.",
                }
            ],
        },
        {
            "label": "Do a better trick than him",
            "description": "You once pulled a coin out of your nan's ear.",
            "critical_success": "You make Montgomery disappear. Nobody, including you, knows how. You become the star for the rest of the tour.",
            "success": "You pull a pigeon out of his hat. He didn't put one there. The crowd prefers you, and he knows it.",
            "mild_success": "Your coin trick works, just. Some polite clapping and one very loud gran.",
            "mild_failure": "You drop the coin, then the second coin, then the hat. Montgomery helps you off the stage gently.",
            "failure": "Your trick sets fire to the curtains. The assistant finally gets to use the extinguisher, on you.",
            "critical_failure": "You accidentally make yourself disappear. You reappear three hours later inside the theatre's broom cupboard.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Pretend you're asleep",
            "description": "He can't pick you if you're unconscious.",
            "critical_success": "Montgomery is so impressed by your commitment that he declares you 'hypnotised' and lets you nap through a lovely show.",
            "success": "He moves on to the man next to you. You enjoy the rest of the show from a safe distance.",
            "mild_success": "It works, but you genuinely fall asleep and miss the end. Still, nobody sawed you.",
            "mild_failure": "He picks you anyway and you're levitated while 'asleep'. You have to keep your eyes shut for twenty minutes.",
            "failure": "You snore during the dramatic silence. Every head turns. The spotlight stays on you for the whole second act.",
            "critical_failure": "You're carried on stage asleep and woken up inside the box. The saw is already moving.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_competitive_napping",
                                "option": "go_for_the_deep_sleep_title",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your napping is competition standard. Montgomery prods you, admires the technique and moves on.",
                    "failure": "You pretend so well that you really fall asleep, and wake up in the box with the saw.",
                },
            ],
        },
        {
            "label": "Juggle his things on a unicycle",
            "key": "juggle_his_props_from_a_unicycle",
            "description": "You always have this skill ready.",
            "critical_success": "Saw, extinguisher and assistant's hat all in the air while you pedal round him. Montgomery bows to you, on stage, and offers you a fee.",
            "success": "You borrow a unicycle from the side of the stage and juggle three top hats. The crowd loves you.",
            "mild_success": "You keep two things up. It's still more than he managed.",
            "mild_failure": "You drop a hoop on his foot. He smiles through it, horribly.",
            "failure": "You shouldn't juggle a saw. You go home with a small cut and no clapping.",
            "critical_failure": "You ride straight into the magic vanishing cupboard and nobody finds you until the next afternoon show.",
            "conditions": {"experiences": ["juggling"]},
            "checks": {"fitness": 1},
            "effects": {"money": "+S", "social": "+L"},
            "failure_effects": {"health": -20},
        },
    ],
}
