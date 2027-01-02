# The Black Bedroom

EVENT = {
    "id": "rebel_bedroom_makeover",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "once": True,
    "title": "The Black Bedroom",
    "description": (
        "You have decided your bedroom, currently a cheerful yellow, no longer "
        "reflects the real you. The real you is, apparently, midnight black.\n\n"
        "There is a tin of paint in the garage and your parents are out "
        "until six. You have one afternoon."
    ),
    "options": [
        {
            "label": "Paint the lot black",
            "description": "Walls, ceiling, window frame.",
            "critical_success": "It's astonishing. Your room looks like a very expensive cave, and your parents, instead of shouting, ask if you'd do the hall.",
            "success": "A deep, moody black. It looks great, if a bit like a cupboard, and your mum calls it 'brave'.",
            "mild_success": "The walls are black, the ceiling is greyish, and most of the window is still a window. It's fine, if you don't look closely.",
            "mild_failure": "You run out of paint in the middle of the third wall. The room is now striped, which is a different look.",
            "failure": "The paint is shiny and still wet at bedtime. Your pillow now has a black mark that will never come out.",
            "critical_failure": "You knock the tin over the carpet. It looks like a very large, very dark cat has lived there for years. Mum sends you the bill for a new one.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {"critical_failure": -90},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "rebel_goth_phase", "option": "go_to_the_crypt_gathering"}
                        ]
                    },
                    "success": "A deep, moody black. The strangers from the crypt would approve, and your mum is worried that they might visit.",
                    "mild_success": "It's black enough for the bat, who moves straight into the top corner.",
                    "failure": "Still wet at bedtime. A man from the crypt taps at the window to say it's more of a charcoal.",
                }
            ],
        },
        {
            "label": "Do just one wall",
            "description": "A feature wall. It's a look.",
            "critical_success": "Your feature wall is so tasteful that your parents repaint the rest to match. You now have a very good bedroom.",
            "success": "One black wall, three yellow. It looks intentional and your friends call it 'moody sunshine'.",
            "mild_success": "A good wall, a bit patchy. You tell everyone the patches are texture.",
            "mild_failure": "You start on the wrong wall, the one with the wardrobe. You have to paint the wardrobe too.",
            "failure": "It looks like a mistake that somebody worked very hard on.",
            "critical_failure": "The wall is a pretty black. So, it turns out, is the other side of it. Mum finds the stain coming through behind the wedding photo, and she is furious.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-XS"},
        },
        {
            "label": "Cover it with posters instead",
            "description": "Lots of posters. All of the posters.",
            "critical_success": "The collage is so intense that a magazine asks to photograph it. You become, briefly, a local interior designer.",
            "success": "The walls vanish under a happy mess of band faces. It's great and entirely reversible.",
            "mild_success": "It looks good from the bed. From the door, it looks like a bus stop.",
            "mild_failure": "The posters keep falling off, and you spend more time sticking them back up than looking at them.",
            "failure": "You use something strong to stick them up, and when they come down, so does some wall.",
            "critical_failure": "The poster of your favourite band peels away to reveal a poster of a different band, from when you were nine.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask your parents first",
            "description": "Radical, but honest.",
            "critical_success": "Your parents are so moved by being asked that they buy the paint and help. You spend a Sunday painting together and have a lovely day.",
            "success": "They agree on one condition: a dust sheet. You have a lovely room and a clear conscience.",
            "mild_success": "They say yes, but only to dark grey. It is a very grey grey, but it's your grey.",
            "mild_failure": "They ask you to think about it for a month. You think about it for a month. It is a very long time.",
            "failure": "They say no, and then say it again in a gentler voice. You lie on the yellow bed and feel like they really understand you.",
            "critical_failure": "They say no, and then paint the garage black themselves 'as a compromise'. They are very happy about it.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
