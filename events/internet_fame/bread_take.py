# The Bread Opinion

EVENT = {
    "id": "net_bread_take",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Bread Opinion",
    "description": (
        "Late last night you posted: 'Crusts are the best bit of the bread.' "
        "By breakfast it had 90,000 replies. By lunch it was a national debate. "
        "A crust-hating pressure group has called for your arrest.\n\n"
        "Pigeons have gathered outside your window. Lots of pigeons. They seem to be on your side."
    ),
    "options": [
        {
            "label": "Stick to your opinion",
            "key": "double_down",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wanted_bread_of_the_geese",
                                "option": "grab_the_bread_and_run",
                            }
                        ]
                    },
                    "success": "Someone who stole bread from geese is taken very seriously on crusts. The movement adopts you as their leader.",
                    "failure": "Someone posts a video of you running away from the pond with a bag of seeded bread. The march past your house is enormous.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "net_souplord_tea",
                                "option": "bring_bread_and_change_the_subject",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "SoupLord, who has eaten your bread, posts in your defence with full punctuation. The pro-crust movement adopts you both and you're invited to open a bakery.",
                    "failure": "SoupLord joins in to help, with opinions on dunking. Now there are two arguments, and the people who hate crusts are marching past your house.",
                },
            ],
            "description": "Crusts forever. No surrender.",
            "critical_success": "Your follow-up post, 'And the heel is the king of the loaf', unites the nation. Bakeries name a loaf after you.",
            "success": "The pro-crust movement adopts you as their leader. You're invited to open a bakery.",
            "mild_success": "Half the internet loves you, half hates you. That's a good day online.",
            "mild_failure": "Someone finds an old post where you cut the crusts off. Hypocrite, says the internet.",
            "failure": "The people who hate crusts organise a march past your house. They throw sandwiches. Crustless ones.",
            "critical_failure": "A sandwich shop releases a 'You' sandwich: all crust, no filling. It's a joke about you. It sells out.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Say you're very, very sorry",
            "key": "issue_a_grovelling_apology",
            "description": "'I regret my crust remarks.'",
            "critical_success": "Your apology is so moving and well written that both sides stop fighting. Bread peace at last. You might even win a prize for it.",
            "success": "The apology works. The internet moves on to arguing about jam.",
            "mild_success": "Mostly accepted, though some say it 'lacked sincerity, like a crustless sandwich'.",
            "mild_failure": "The apology is mocked as 'half-baked'. There are bread jokes. So many bread jokes.",
            "failure": "Both sides hate the apology. The pigeons leave in disgust.",
            "critical_failure": "You accidentally post the apology to your nan's knitting group. They also hate crusts. You've lost Nan.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"social": -35, "happiness": -25},
        },
        {
            "label": "Rally the pigeons",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "net_pigeon_fan_page"}],
                        "not_happened": [
                            {"event": "net_kevin_is_missing", "outcome": "loss"},
                            {
                                "event": "net_pigeon_fan_page",
                                "option": "feed_kevin_better_seed",
                                "outcome": "critical_failure",
                            },
                        ],
                    },
                    "success": "Kevin agrees with you. Behind him the pigeons form the word 'CRUST' in the sky. The video is everywhere. You've won.",
                    "failure": "Kevin, who has his own things to sell, sides against you. The pigeons turn. You're the one with the bread.",
                }
            ],
            "description": "They're already outside. They're ready.",
            "critical_success": "The pigeons march on the anti-crust headquarters in perfect formation. The debate ends. Pigeons everywhere salute you.",
            "success": "The pigeons form the word 'CRUST' in the sky. The video is everywhere. You've won.",
            "mild_success": "The pigeons look interested, eat your bread and leave. Still, a nice photo.",
            "mild_failure": "The pigeons wander off halfway through your speech. One stays. It's not listening.",
            "failure": "The pigeons turn on you. You're the one with the bread.",
            "critical_failure": "The pigeons take your phone and post that crusts are terrible. From your account. It gets more likes than anything you've ever posted.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Log off and make toast",
            "description": "With the crusts on. Quietly.",
            "critical_success": "The best toast of your life. When you log back in a week later, the internet has completely forgotten. Perfect.",
            "success": "You make toast, read a book and feel much better.",
            "mild_success": "Nice toast, though you check your phone every four minutes.",
            "mild_failure": "Your toast burns. Somehow, that's in the news too.",
            "failure": "Somebody photographs you buying bread and posts it with the headline 'CRUST FIEND STRIKES AGAIN'.",
            "critical_failure": "Your toaster, which has followed the debate, refuses to toast crusts. You're at war with your own kitchen.",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
