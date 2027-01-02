# A job for people who finished a degree (college_graduation_goose gives the "degree" experience).

EVENT = {
    "id": "college_graduate_job_offer",
    "stages": ["young_adult", "adult"],
    "max_age": 40,
    "conditions": {"experiences": ["degree"], "flags": ["-graduate_offer_seen"]},
    "title": "The Job for Graduates",
    "description": (
        "An envelope with a gold badge on it arrives. Inside is a thick, cream-coloured letter from a company called Pemberton, Pemberton & Gently, who are 'looking for people with a degree, a pulse and a good firm handshake'.\n\nThey would like to meet you. They say it twice."
    ),
    "options": [
        {
            "label": "Take the training job",
            "key": "take_the_graduate_scheme",
            "description": "Two years trying different teams, a name badge and a free mug.",
            "critical_success": "You start on a good salary, the mug is lovely and your first manager is a person who has read your whole CV.",
            "success": "You start on a good enough salary, work in two teams and get your own name badge.",
            "mild_success": "The pay is fine, the work is boring and the mug has a chip. It's a start.",
            "mild_failure": "They say they might offer you a trial one day. They post you a name badge that says 'NOT SURE YET'.",
            "failure": "They say they'd love to, then they say they'd love to later, then they stop replying.",
            "critical_failure": "You turn up on the wrong day, in the wrong building, with the wrong shoes. They remember.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "happiness": "+S", "money": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"income": "+3", "flags": ["has_job", "graduate_offer_seen"]},
            "failure_sets": {"flags": ["graduate_offer_seen"]},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "college_reply_all_lecturer"}]},
                    "success": "Your interviewer is a Pemberton, and has heard about 'the sedative with a lanyard' (someone so dull they send people to sleep). He hates his cousin. You're hired.",
                    "failure": "Your interviewer is a Pemberton, and the family has all read your email. They stop replying.",
                },
            ],
        },
        {
            "label": "Ask for more",
            "key": "negotiate_for_more",
            "description": "You have a degree. You know your worth.",
            "critical_success": "They agree to everything: more money, a parking space and a title with the word 'Head' in it.",
            "success": "They grumble, but they raise the offer. You have one very good week.",
            "mild_success": "They add a small amount and a second mug.",
            "mild_failure": "They say they'll think about it, and make you wait a very long time.",
            "failure": "They withdraw the offer on the grounds that you 'seem expensive'.",
            "critical_failure": "You ask for double. They call security, although you were already leaving.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"income": "+4", "flags": ["has_job", "graduate_offer_seen"]},
            "failure_sets": {"flags": ["graduate_offer_seen"]},
        },
        {
            "label": "Frame the letter and keep looking",
            "description": "It's a lovely letter. It deserves a frame.",
            "critical_success": "You frame it, and it opens a conversation at every party. A dozen people want to know what else you turned down.",
            "success": "The letter looks fantastic on the wall. You don't regret a thing.",
            "mild_success": "You feel proud for a week. Then you start wondering about the rent.",
            "mild_failure": "The frame costs more than the letter was worth.",
            "failure": "You realise the letter was the only offer. The frame is already on the wall.",
            "critical_failure": "Pemberton, Pemberton & Gently see the frame in the background of a video call. They are not amused.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["has_job"]},
                    "failure": "You realise it was a better offer than the job you've got. The frame is already on the wall.",
                }
            ],
            "sets": {"flags": ["graduate_offer_seen"]},
            "failure_sets": {"flags": ["graduate_offer_seen"]},
        },
        {
            "label": "Tear it up and go travelling",
            "description": "Life is for living.",
            "critical_success": "You see the world and send them a postcard from every country. Two of them offer you a job.",
            "success": "A glorious few months with a rucksack. You'd do it again.",
            "mild_success": "You get home with a tan and a lot of stories but not much money.",
            "mild_failure": "You get as far as the airport and lose your passport.",
            "failure": "You come back broke, and the scheme has a long waiting list now.",
            "critical_failure": "You spend a week in an airport bar, in another country, with someone else's passport.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1, "social": 1},
            "effects": {"happiness": "+L", "money": "-M"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["has_job"]},
                    "success": "You take all your holiday at once, and some you made up. A glorious few weeks with a rucksack, and your desk is still there at the end.",
                }
            ],
            "sets": {"flags": ["graduate_offer_seen"], "experiences": ["travelled"]},
            "failure_sets": {"flags": ["graduate_offer_seen"]},
        },
    ],
}
