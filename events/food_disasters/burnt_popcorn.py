# The Burnt Popcorn

EVENT = {
    "id": "food_burnt_popcorn",
    "conditions": {"flags": ["has_job"]},
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Burnt Popcorn",
    "description": (
        "You pressed the wrong button on the microwave. Four minutes instead of two. "
        "The whole building now smells like a tyre fire in a cinema.\n\n"
        "The smell has made its way through two floors. Someone has opened a window and said 'who did that?' in a very quiet voice."
    ),
    "options": [
        {
            "label": "Own up at once",
            "conduct": "honest",
            "description": "Honesty is the best policy. Smell is the worst.",
            "critical_success": "You confess so cheerfully that everyone cheers. Someone makes you a certificate and the smell is forgiven.",
            "success": "People laugh, you apologise, and a colleague gives you a bag of fresh popcorn from the cupboard. It is a very kind gesture.",
            "mild_success": "You admit it and get a few sighs. The smell stays, but so does your good name.",
            "mild_failure": "You own up and get a long, stern look from the office manager. Then a laminated sign about microwave settings appears.",
            "failure": "People thank you for your honesty and open every window. It is four degrees outside.",
            "critical_failure": "You confess to the wrong smell. It turns out the building had a different one entirely and now you are blamed for both.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
        },
        {
            "label": "Open all the windows",
            "description": "Fresh air and plausible deniability.",
            "critical_success": "A great breeze carries the smell away and by lunch it has gone. Everyone just assumes it was the drains.",
            "success": "The windows do their job. By mid-afternoon the smell is mostly memory and nobody has looked at you strangely.",
            "mild_success": "The smell fades a bit. You get away with it, but a colleague gives you a little sniff.",
            "mild_failure": "A gust blows the smell into the meeting room. You can hear the client coughing politely.",
            "failure": "The windows will not open past a crack. The smell settles into the carpet like a happy cat.",
            "critical_failure": "The fire alarm goes off. The whole building stands in the car park and somebody hands you a clipboard.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"stress": "-XS", "health": "-XS"},
        },
        {
            "label": "Blame the vending machine",
            "conduct": "shifty",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "freak_vending_machine_grudge"}]},
                    "success": "Nobody can disprove it, and you speak with real feeling. You and vending machines have history.",
                    "failure": "The bag is still in the bin with your name on it. Somewhere, a vending machine you once knew is delighted.",
                }
            ],
            "description": "It looks guilty enough.",
            "critical_success": "The vending machine is formally accused and a technician is called. You are thanked for flagging it. You do not feel good about this, but you do feel safe.",
            "success": "Nobody can disprove it. The machine gets a little sign taped on that says 'DO NOT TRUST'.",
            "mild_success": "People half believe you. The machine stays on trial for the rest of the day.",
            "mild_failure": "A sharp colleague points out that the vending machine doesn't do popcorn.",
            "failure": "The popcorn bag is still in the bin with your name on a sticky note you forgot about.",
            "critical_failure": "The machine is replaced at great expense and you are asked to sign the paperwork. You do it in a small, shaky hand.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Eat the evidence",
            "description": "It's only a bit blackened.",
            "critical_success": "It turns out the burnt bits taste like smoky toffee. You finish the lot and start a trend.",
            "success": "It's acrid, but you eat it with the face of someone who has made peace. A colleague asks for a bit.",
            "mild_success": "You eat half of it. The rest goes in the bin while no one is looking.",
            "mild_failure": "It tastes like a campfire that has had bad news. You finish a handful and regret all of it.",
            "failure": "Your mouth tastes of ash for the rest of the day. Everybody can smell it on you.",
            "critical_failure": "A kernel the size of a pebble breaks a filling. You spend the afternoon on the phone to a dentist.",
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+XS", "health": "-XS", "stress": "+XS"},
        },
    ],
}
