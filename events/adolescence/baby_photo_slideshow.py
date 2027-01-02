# The Baby Photo Slideshow

EVENT = {
    "id": "rebel_baby_photo_slideshow",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "title": "The Baby Photo Slideshow",
    "description": (
        "Your dad has found the old projector and is setting it up in the "
        "living room, just as your friends arrive. He says it is a 'little "
        "surprise'. The first slide is you, in a bucket, wearing a crown.\n\n"
        "There are about three hundred more."
    ),
    "options": [
        {
            "label": "Enjoy it",
            "key": "own_it",
            "description": "Cheer the bucket on.",
            "critical_success": "You talk through every slide like a nature programme on TV. Your friends cry laughing and ask for another show.",
            "success": "You laugh at yourself and the room warms to you. The bucket becomes a legend.",
            "mild_success": "You laugh along, and only want to disappear at the bath one.",
            "mild_failure": "You joke through the first fifty slides, then run out of jokes.",
            "failure": "Nobody laughs at your jokes, and the photo of you on the potty needs no words.",
            "critical_failure": "Dad adds a live commentary, and everyone calls you Bucket for months.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "not_happened": [
                            {"event": "rebel_school_photo_day", "option": "hide_in_the_toilets"}
                        ],
                        "happened": [{"event": "rebel_school_photo_day"}],
                    },
                    "success": "Slide ninety is School Photo Day, goose's lighting and all. You take a bow. The room is yours.",
                    "mild_success": "It goes well until Dad reaches School Photo Day and asks everyone to take a moment.",
                    "failure": "Then comes School Photo Day, two metres wide on the living room wall, and your jokes die.",
                }
            ],
        },
        {
            "label": "Unplug the projector",
            "description": "A sudden power cut.",
            "critical_success": "The bulb pops dramatically and Dad blames the bulb. Everyone moves on to pizza.",
            "success": "The projector dies, and Dad says he'll fix it tomorrow. He won't.",
            "mild_success": "It goes dark, but Dad starts reading out captions he knows by heart.",
            "mild_failure": "You pull the wrong plug and kill the lamp, the fridge and the Wi-Fi.",
            "failure": "Dad catches you, says you're trying to ruin it and starts again from slide one.",
            "critical_failure": "The projector comes back on, now stuck on the bucket picture. It stays up all evening. The toaster has heard what you did.",
            "critical_failure_sets": {"rep": {"appliances": "-2"}},
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Distract the room",
            "description": "Offer snacks and a better game.",
            "critical_success": "You start a game so good that Dad joins in. The slideshow is forgotten for ever.",
            "success": "The crisps and a card game win everyone over. Dad turns the projector off, a bit upset but still happy.",
            "mild_success": "Half the room follows you to the kitchen. The other half stays for slides.",
            "mild_failure": "You offer snacks, but they take them back to the slides.",
            "failure": "The snacks run out, and your friends go back to watch you at age four being a tree.",
            "critical_failure": "The card game turns into a row, and the slideshow carries on in the background, louder.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Hide in the clothes cupboard",
            "key": "hide_in_the_airing_cupboard",
            "description": "It will all be over soon.",
            "critical_success": "Nobody finds you, and the cupboard is warm and smells of towels. You come out feeling great when it's over.",
            "success": "You wait out the whole show in warm peace.",
            "mild_success": "You hide well, but hear all the laughing through the door.",
            "mild_failure": "Your friends find you in ten minutes. They put you on slide three hundred and one.",
            "failure": "You get stuck among the towels and have to be pulled out by two people.",
            "critical_failure": "The door sticks. You are freed at the end, to a round of applause and a photo.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "social": "-S"},
        },
    ],
}
