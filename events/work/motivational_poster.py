# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_motivational_poster [work/after_work_motivational_poster.py]: draw_a_moustache_on_the_lighthouse on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Motivational Poster

EVENT = {
    "id": "work_motivational_poster",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Motivational Poster",
    "description": (
        "Head office has sent a poster to every desk. It shows a lighthouse in a storm, with the "
        "words 'SYNERGY IS A JOURNEY, NOT A DESTINATION'. The lighthouse appears to be on fire.\n\n"
        "Management would like each team to 'engage with it' by Thursday."
    ),
    "options": [
        {
            "label": "Write a thoughtful response",
            "description": "Take it seriously. Don't be funny.",
            "critical_success": "Your response is so earnest that head office puts it in the newsletter and sends you a branded mug as a thank-you.",
            "success": "Your note is clear and warm, and the boss reads it out at the team meeting with a straight face.",
            "mild_success": "The note is fine, if a bit long. Someone says 'nice one' without looking up.",
            "mild_failure": "You wrote three paragraphs on the burning lighthouse and nobody read past the first.",
            "failure": "You accidentally reveal in your note that the lighthouse is clearly on fire. This is treated as negative.",
            "critical_failure": "Your thoughtful response is forwarded to head office as an example of 'unhelpful engagement'. There is a form.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Draw a moustache on the lighthouse",
            "description": "Improve it.",
            "critical_success": "The moustache is so good the whole team follows suit. By Friday the poster is a hit, and head office puts out a statement calling it 'viral'.",
            "success": "The moustache is excellent and half the floor joins in. It becomes the brightest corner of the office.",
            "mild_success": "A few people smile. One person draws a monocle.",
            "mild_failure": "You can't quite get the shape right and it looks like a smudge. The lighthouse looks ill.",
            "failure": "The marker was permanent and so was the poster. You are asked to pay for a new one.",
            "critical_failure": "It turns out the poster was a signed original, sent by head office as a personal gift. You will be hearing about this.",
            "checks": {"happiness": 1, "social": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_fake_moustache",
                                "option": "try_the_moustache",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "failure": "The marker is permanent. Like Maureen, your manager keeps the evidence on the wall, and sends you the bill.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "rebel_fake_moustache", "option": "try_the_moustache"}
                        ]
                    },
                    "success": "You know moustaches. This one would have got past Maureen. Half the floor joins in.",
                    "mild_success": "It's a fine moustache, though the lighthouse still looks under eighteen.",
                    "failure": "The marker is permanent. At least the last moustache came off. You are asked to pay for a new poster.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "rebel_fake_moustache", "option": "two_in_a_trench_coat"}
                        ]
                    },
                    "success": "You know moustaches. This one would have got past Maureen. Half the floor joins in.",
                    "mild_success": "It's a fine moustache, though the lighthouse still looks under eighteen.",
                    "failure": "The marker is permanent. A trench coat won't get you out of paying for a new poster.",
                },
            ],
        },
        {
            "label": "Hang it by the bins",
            "description": "Where it belongs.",
            "critical_success": "The poster looks perfect by the bins. Someone starts a small shrine nearby and calls it 'the Lighthouse Annexe'.",
            "success": "Nobody mentions the poster again and you have a pleasant, quiet week.",
            "mild_success": "It stays up for a day before a cleaner moves it to somewhere even less visible.",
            "mild_failure": "Someone from head office visits and spends five minutes finding the poster before looking at you.",
            "failure": "It's discovered on the Friday walkaround. Your manager asks 'why does this smell like fish?'",
            "critical_failure": "The poster, now stuck to a bin, is carried out of the building by the bin men. It is replaced, within the hour, by six more.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Make it a team game",
            "description": "Count the things that are wrong with it.",
            "critical_success": "The team finds forty-one problems and the winner gets a certificate. The boss is so pleased that they forget to be cross.",
            "success": "The team has a lovely time and finds twenty-two things. Even head office says it 'shows engagement'.",
            "mild_success": "The game is fun for ten minutes, then someone brings up the fire again.",
            "mild_failure": "Half the team refuses to play and the other half argues about the rules.",
            "failure": "The list is accidentally emailed to head office, with the words 'and the font'.",
            "critical_failure": "The list gets read out at the all-staff call. The font is changed, and so is your desk.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
    ],
}
