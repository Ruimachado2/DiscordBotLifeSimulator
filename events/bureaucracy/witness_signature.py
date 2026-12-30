# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_witness_signature [bureaucracy/after_admin_witness_signature.py]: ask_the_soup_van_woman on a win (in 2 to 8 days)
#   after_admin_witness_signature_badly [bureaucracy/after_admin_witness_signature_badly.py]: ask_the_soup_van_woman on a loss (in 2 to 8 days)
# --- End of story links ---

# The Witness Signature

EVENT = {
    "id": "admin_witness_signature",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Independent Witness",
    "description": "Your form needs a countersignature from someone who has known you for two years, is not related to you, and works in a 'respectable profession'.\n\nYou know a man who sells novelty doormats and a woman who runs a soup van. Neither is sure that counts.",
    "options": [
        {
            "label": "Ask the doormat man",
            "description": "His mats have won a regional award.",
            "critical_success": "He signs with a flourish and declares the form 'a masterpiece'. The office accepts it and wants his card.",
            "success": "He signs in his best handwriting and adds his shop stamp, a small welcoming mat.",
            "mild_success": "He signs, but also tries to sell you a mat that says 'Go Away', for the form's sake.",
            "mild_failure": "He signs in the wrong box and then, flustered, in the right one too. It looks suspicious.",
            "failure": "He has never really known you and says so, at length, in front of other customers.",
            "critical_failure": "He signs, then reads the form and learns what you are asking for. He asks for the mat back that you bought in 2019.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Ask the soup van woman",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_legally_dead"}]},
                    "success": "'Known you two years, and one of them you were dead,' she says, signs with a fat marker and gives you a free soup.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "admin_legally_dead",
                                "option": "attend_your_own_funeral",
                            }
                        ]
                    },
                    "failure": "She says she went to your wake and doesn't sign for people who leave early.",
                },
            ],
            "description": "She is very respectable, mostly.",
            "critical_success": "She signs, stamps it with a soup ladle and the office is so impressed it asks her to witness more things.",
            "success": "She signs with a fat marker and gives you a free soup, which makes the process feel official.",
            "mild_success": "She signs, but the signature has a small stain of tomato. It's accepted as 'a feature'.",
            "mild_failure": "She signs, but writes her job as 'soup', which the office will not take.",
            "failure": "She is busy with a queue and says to come back when you are hungrier.",
            "critical_failure": "She signs, then the soup van rolls gently down the hill with the form inside it.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Sign it yourself in a different pen",
            "description": "No one is checking, probably.",
            "critical_success": "The office is delighted by your handwriting and asks if you are free for a role as a witness for others.",
            "success": "The new pen works a treat. The form is accepted without a second glance.",
            "mild_success": "It passes, though a clerk holds it up to the light for a bit longer than you would like.",
            "mild_failure": "The clerk notices that your witness uses the same unusual loop on every 'g' as you.",
            "failure": "You are told, kindly, that this is called forgery, and that a form of it is hard to rub out.",
            "critical_failure": "The witness you invented turns out to be a real person, who is now furious at being quoted.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Hire a professional witness",
            "description": "There is a kiosk for it, apparently.",
            "critical_success": "The witness is so thorough she checks your form and finds a mistake that would have cost you a fortune.",
            "success": "She signs, stamps and makes a small speech about honesty. The form sails through.",
            "mild_success": "She signs and charges a booking fee for the speech you did not ask for.",
            "mild_failure": "She charges you and then turns out to have only known you for ten minutes.",
            "failure": "The kiosk is a charity stall for lost mittens. You still pay.",
            "critical_failure": "The kiosk is closed and so is the next one. You pay a parking fine finding both.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_jury_duty_swan"}]},
                    "success": "She was in the public gallery for the swan trial and is honoured to sign for anyone so mixed up in it. The form sails through.",
                    "failure": "Her kiosk has been taken over by the swan. You still pay.",
                },
            ],
        },
        {
            "label": "Ask the charity shop manageress",
            "description": "One afternoon felt like two years.",
            "conditions": {
                "happened": [
                    {"event": "thrift_first_shift", "option": "master_the_till", "outcome": "win"}
                ]
            },
            "critical_success": "'Anyone who can work that till,' she says, and signs with a flourish and a biscuit.",
            "success": "She signs on the counter without reading it.",
            "mild_success": "She signs, if you'll price a box of mugs.",
            "mild_failure": "She signs in the wrong box.",
            "failure": "She can't find her glasses and you can't find her again.",
            "critical_failure": "She witnesses that the till has been sticking ever since you left.",
            "effects": {"stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
