# The School Play

EVENT = {
    "id": "school_play",
    "stages": ["teen"],
    "title": "The School Play",
    "description": (
        "The drama teacher pins a poster to the noticeboard: auditions "
        "for the spring play are on Friday. She catches your eye and "
        "says you'd be perfect for the lead.\n\n"
        "Half the school will be watching opening night."
    ),
    "options": [
        {
            "label": "Audition for the lead",
            "description": "Try for the best part.",
            "critical_success": "You steal the show, the local paper calls you 'a star in the making', and a talent agent in the audience asks for your number.",
            "success": "You land the lead and get a standing ovation on opening night!",
            "mild_success": "You get the lead, but your trousers split during the big song. The audience loves it. You'll be remembered, just not for the singing.",
            "mild_failure": "You get a small part as 'Tree Number Three'. You have one line, which is 'rustle'. You deliver it well.",
            "failure": "You freeze in the audition and forget your lines in front of everyone.",
            "critical_failure": "You trip during the audition, bring the curtain down with you and get tangled in it. Someone films it. It's on every phone in school by lunch.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M", "stress": "+M"},
            "failure_sets": {"personality": {"outgoing": "-1"}},
            "sets": {"personality": {"outgoing": "+1"}},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_interpretive_assembly",
                                "option": "give_it_everything",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You already danced about punctuality in front of the whole school. A lead role is nothing. Standing ovation on opening night!",
                    "mild_success": "You get the lead, on condition that you don't turn any of it into a dance.",
                    "failure": "The drama teacher asks you to 'stop moving like punctuality'. You lose your place and forget your lines.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_teen_understudy",
                                "option": "learn_his_lines",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After taking Gerry's place on stage, a school audition is easy. You land the lead and get a standing ovation.",
                    "failure": "You freeze, and out comes one of Gerry's lines, cough and all.",
                },
            ],
        },
        {
            "label": "Join the stage crew",
            "description": "All the fun, none of the spotlight.",
            "critical_success": "Your set is so good the audience applauds it before the actors even come on. The drama teacher gives you a crew award.",
            "success": "You build an amazing set and become part of a close team.",
            "mild_success": "The set looks great, but one door is only painted on and an actor walks straight into it. The crew find it hilarious. So do you.",
            "mild_failure": "Your castle wobbles all night and the actors stand very still to avoid touching it. Nothing collapses, but nobody breathes.",
            "failure": "A piece of scenery collapses mid-show. Everyone knows it was yours.",
            "critical_failure": "Your fog machine goes off at full blast. Nobody can see the stage, the fire alarm goes off and the whole school is evacuated onto the field.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"social": "+S", "happiness": "+S", "intelligence": "+XS"},
        },
        {
            "label": "Rewrite the script",
            "description": "The play is boring. You can fix it.",
            "critical_success": "Your rewrite is a huge hit. The head asks for an extra performance and a real theatre company asks to put on your version.",
            "success": "Your rewrite is hilarious. The audience laughs in all the right places.",
            "mild_success": "Your rewrite is funny, but half the cast forget the new lines and make up their own. It mostly works. Someone ends up playing a talking horse.",
            "mild_failure": "The teacher keeps only your new title. The play is exactly the same, except now it's called 'Dragon Explosion 3'. Nobody is happy.",
            "failure": "The teacher hates your changes and the cast has to relearn everything.",
            "critical_failure": "Your rewrite accidentally includes a scene mocking the head. It gets the biggest laugh of the night, followed by a week of detention.",
            "conditions": {"intelligence": {"min": 60}},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M", "social": "+XS"},
        },
        {
            "label": "Skip it",
            "description": "Theatre isn't your thing.",
            "critical_success": "You finish all your homework for the term, pick up a new hobby and still catch the last night of the play from the back row.",
            "success": "You use the free afternoons to get ahead on homework.",
            "mild_success": "You get some homework done, then spend most of the afternoon watching rehearsals through a window. Half productive.",
            "mild_failure": "You meant to study but napped through most of the free afternoons. Then everyone came back talking about the cast party.",
            "failure": "Everyone talks about the play for weeks and you feel left out.",
            "critical_failure": "You skip the play, but someone falls ill and you're made to join in anyway. You end up on stage, unrehearsed, dressed as a cow.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "intelligence": "+XS"},
        },
        {
            "label": "Offer an interpretive dance instead",
            "description": "You've done punctuality. You can do anything.",
            "critical_success": "The drama teacher rewrites the whole play around your dance. It tours two other schools.",
            "success": "Your dance becomes the opening number and people talk about it for weeks.",
            "mild_success": "You're cast as a tree with a lot of freedom.",
            "mild_failure": "The teacher says it's 'brave' and puts you on lights.",
            "failure": "You take down the noticeboard during the finale of your audition.",
            "critical_failure": "You're banned from the hall, the stage and anything to do with rhythm.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conditions": {
                "happened": [
                    {"event": "school_interpretive_assembly", "option": "give_it_everything"}
                ]
            },
        },
    ],
}
