# Welly Wanging

EVENT = {
    "id": "sport_welly_wanging",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Welly Wanging Final",
    "description": (
        "The village fete has a welly-wanging contest, and the record has stood since 1987. "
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
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Throw it gently and aim for style",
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
            "description": "A size fourteen. Physics will do the rest.",
            "critical_success": "The big welly goes miles. You are asked to lend it to the county team.",
            "success": "The big welly has real heft. A solid second throw and a round of applause.",
            "mild_success": "It goes a fair way, though you have to walk back in one sock.",
            "mild_failure": "The welly is so heavy that you pull a muscle. It goes nowhere.",
            "failure": "The welly is still full of someone else's rainwater. It lands on you.",
            "critical_failure": "The welly belonged to the head judge, who is now watching you throw it into a pond.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Hold the tape measure",
            "description": "Volunteer, and watch from a safe distance.",
            "critical_success": "You get the best view, the best biscuit and a thank-you in the parish newsletter.",
            "success": "A pleasant afternoon of calling out numbers. Everyone thinks you are marvellous.",
            "mild_success": "You measure a few throws. A child tells you that you are doing it wrong.",
            "mild_failure": "You trip over the tape and measure one throw twice.",
            "failure": "A flying welly clips your hat. You are not injured, only offended.",
            "critical_failure": "You are measuring when a welly lands on the tea tent. You are the one who has to apologise.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
    ],
}
