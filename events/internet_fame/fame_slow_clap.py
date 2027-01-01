# The Slow Clap

EVENT = {
    "id": "fame_slow_clap",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
    "title": "The Slow Clap",
    "description": (
        "A video of you finally parking in a tricky space after seven "
        "attempts has gone round the internet. Under it, thousands of "
        "strangers have posted 'the slow clap' in animated form.\n\n"
        "It is a very supportive pile-on, which feels odd."
    ),
    "options": [
        {
            "label": "Take a bow in the comments",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You reply from the wrong account, your nan's. Her whole knitting circle wades into the comments, applauding too.",
                },
                {
                    "conditions": {"flags": ["mood_viral"]},
                    "success": "You're already everywhere this week, and you take the bow like a seasoned performer. They adore you.",
                    "failure": "Twice famous in one week is apparently too much. Your thank-you has a typo and they clap even harder.",
                },
            ],
            "description": "Gracious, with a smiley face.",
            "critical_success": "Your reply goes viral on its own and you become the patron saint of bad parkers. A driving school sends you a thank-you hamper.",
            "success": "You thank everyone warmly and they love it. You feel truly appreciated.",
            "mild_success": "A few people reply with their own parking stories. A pleasant evening of chat.",
            "mild_failure": "You reply a little too late and the world has moved on to a goat in a hat.",
            "failure": "Your thank-you contains a typo that turns it into something rude. Everyone claps even harder.",
            "critical_failure": "You reply from the wrong account, your work one. Your boss wades into the comments, applauding too.",
            "performance_lost": {"critical_failure": "-M"},
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Do it again, on purpose, live",
            "description": "Prove it wasn't a fluke.",
            "critical_success": "You park perfectly in a single move. The live crowd gives a standing slow clap and a local garage offers you a free MOT.",
            "success": "You park it in three goes and the crowd is delighted. You feel like a minor sporting hero.",
            "mild_success": "You park it in five goes, a decent showing. The clapping is slightly less slow.",
            "mild_failure": "You park it in nine goes, and the crowd chants its way through each one. It's embarrassing but weirdly joyful.",
            "failure": "You scrape the bumper on a bin and have to pay. The crowd claps even slower.",
            "critical_failure": "You scrape a parked car, a van and a very expensive bollard. The crowd stops clapping and starts filming differently.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+S", "money": "-S"},
            "money_lost": {"critical_failure": -250, "failure": "-S"},
        },
        {
            "label": "Ask them to stop clapping",
            "description": "Politely, please.",
            "critical_success": "The clap becomes a quiet, respectful nod. Strangers send you a single thumbs-up each and your peace is restored.",
            "success": "Most of the clapping fades away, and you manage to keep your dignity. Only a few die-hards remain.",
            "mild_success": "It dies down slowly, like the clap itself. A few people keep going out of loyalty.",
            "mild_failure": "Your plea is clapped, and then clapped again. You can hear it in your sleep.",
            "failure": "Asking them to stop is taken as a joke, and the clapping triples overnight.",
            "critical_failure": "Your request is turned into a slow-clap remix with a bass drop. It reaches number four in the local playlist.",
            "checks": {"social": 1},
            "effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Take a driving lesson in secret",
            "description": "Quietly improve.",
            "critical_success": "The instructor is a genius and you leave with a skill and a great new confidence. Parking is now your party trick.",
            "success": "You learn a few tricks and your next park is much neater. A small, private win.",
            "mild_success": "The lesson helps a little, though the instructor sighs a great deal. Parking is better, mostly.",
            "mild_failure": "The instructor recognises you from the video and asks for a selfie. You learn almost nothing.",
            "failure": "The lesson is a tense, silent hour and you drive home in the wrong gear.",
            "critical_failure": "You stall in front of the whole street, and a neighbour films you. The second video is even more popular.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"intelligence": "+S", "money": "-S"},
        },
    ],
}
