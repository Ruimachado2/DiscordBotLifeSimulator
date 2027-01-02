# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_welly_1987 [sports_and_competitions/welly_1987.py]: go_for_the_record on a big win (in 3 to 12 days)
# --- End of story links ---

# Welly Wanging

EVENT = {
    "id": "sport_welly_wanging",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Welly Wanging Final",
    "description": (
        "The village fete has a welly-wanging contest, and people still talk about the throw of 1987. "
        "The field is soft, the wind is behind you, and the lady with the clipboard has a very long tape measure.\n\n"
        "You have one welly each. How do you throw it?"
    ),
    "options": [
        {
            "label": "Go for the record",
            "description": "A full run-up and a roar.",
            "critical_success": "The welly sails over the hedge, over the tea tent and into the vicar's greenhouse. It is a new record, and the clipboard lady has to sit down.",
            "success": "A magnificent throw, well past the old mark. You win a rosette and a jar of marmalade.",
            "mild_success": "A decent throw. Second place, and a small jar of chutney.",
            "mild_failure": "The welly slips off early and goes straight up. It comes down on your own head.",
            "failure": "You let go too late and the welly goes backwards into the queue for the tombola.",
            "critical_failure": "The welly goes sideways into the judges' table and takes out the tea urn. Nobody is cross, but nobody makes eye contact either.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "The chads taught you to use your hips. The welly goes well past the old mark, and someone far off shouts 'great form, champ'.",
                    "failure": "You put your whole leg day into it and let go late. The welly goes backwards into the tombola queue.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_roadshow",
                                "option": "join_the_welly_throwing",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You practised this at the Puddle FM Roadshow. A magnificent throw, well past the old mark.",
                    "failure": "It is the Roadshow all over again, only backwards, into the tombola queue.",
                },
            ],
        },
        {
            "label": "Throw it gently and aim for style",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_welly_1987",
                                "option": "give_him_the_record_back",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "A graceful throw. The man from 1987 leads the applause from beside his restored name.",
                    "failure": "It lands in a cowpat. The man from 1987 looks away, because he is loyal to you.",
                },
            ],
            "description": "Points for elegance, surely.",
            "critical_success": "Your welly turns twice in the air and lands upright. There is no style prize, so the village invents one on the spot.",
            "success": "A graceful, mid-range throw. The crowd claps politely, which is the highest praise in the village.",
            "mild_success": "It lands upright but not very far. You get a nod.",
            "mild_failure": "The welly goes about four feet and sits there looking embarrassed.",
            "failure": "It lands in a cowpat. The judges decide it is too far gone to measure.",
            "critical_failure": "It lands in the cowpat so neatly that you have to fetch it yourself in front of everyone.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Borrow a bigger welly",
            "description": "A size fourteen. Its size will do the rest.",
            "critical_success": "The big welly goes miles. You are asked to lend it to the county team.",
            "success": "The big welly is nice and heavy. A solid second throw and a round of applause.",
            "mild_success": "It goes a fair way, though you have to walk back in one sock.",
            "mild_failure": "The welly is so heavy that you pull a muscle. It goes nowhere.",
            "failure": "The welly is still full of someone else's rainwater. It lands on you.",
            "critical_failure": "The welly belonged to the head judge, who is now watching you throw it into a pond.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Hold the tape measure",
            "description": "Volunteer, and watch from a safe distance.",
            "critical_success": "You get the best view, the best biscuit and a thank-you in the parish newsletter.",
            "success": "A pleasant afternoon of calling out numbers. Everyone thinks you are marvellous.",
            "mild_success": "You measure a few throws. A child tells you that you are doing it wrong.",
            "mild_failure": "You trip over the tape and measure one throw twice.",
            "failure": "A flying welly clips your hat. You are not injured, only offended.",
            "critical_failure": "You are bent over the tape when a size twelve welly arrives from the far end of the field at record speed. It is the longest throw since 1987, and you never hear it measured.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
            "deadly": "Hit by a rubber boot while measuring somebody else's",
        },
        {
            "label": "Wang it with your third arm",
            "description": "The rules only say 'hands'. They never say how many.",
            "conditions": {"flags": ["mut_third_arm"]},
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "All three arms let go at different times. The welly goes into the tea urn and you go with it.",
            "failure": "The third arm throws it backwards while the other two are still aiming.",
            "mild_failure": "A steward rules that three-armed throwing is under review, and reviews it until teatime.",
            "mild_success": "A respectable throw, after a short argument with the clipboard lady about arms.",
            "success": "The third arm whips the welly clean past the old record. There's nothing in the rules about it. They've checked.",
            "critical_success": "The welly is never found. The record is now simply written down as 'far'.",
        },
        {
            "label": "Use the little finger",
            "description": "The old way, from 1987.",
            "critical_success": "The welly leaves your hand like a swallow. The man from 1987 removes his hat and weeps.",
            "success": "All in the little finger. The welly goes well past the old mark.",
            "mild_success": "A good throw, though the finger will need a rest.",
            "mild_failure": "You think so hard about the finger that you forget to let go on time.",
            "failure": "The finger does its part. The rest of you sends the welly into the tombola.",
            "critical_failure": "The finger is caught in the welly and you follow it over the rope.",
            "conditions": {
                "happened": [
                    {
                        "event": "sport_welly_1987",
                        "option": "ask_him_to_teach_you_the_old_way",
                        "outcome": "win",
                    },
                ],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-XS",
            },
        },
    ],
}
