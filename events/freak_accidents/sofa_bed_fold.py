# The Sofa Bed Fold

EVENT = {
    "id": "freak_sofa_bed_fold",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Sofa Bed Fold",
    "description": (
        "A guest is staying and you have bravely offered the sofa bed. "
        "It has not been opened since 2009 and it creaks like an old "
        "ship.\n\n"
        "You pull the handle. Something inside goes 'tonk'."
    ),
    "options": [
        {
            "label": "Pull it open firmly",
            "description": "Confidence is key.",
            "critical_success": "The bed unfolds as smooth as a magic trick, and a long-lost fiver, a hair clip and a sock fall out. You feel like a professional.",
            "success": "With one heave the bed opens, fully made, ready to sleep on. The guest looks impressed and slightly worried.",
            "mild_success": "The bed opens after a bit of language and a kick. It is lopsided but usable.",
            "mild_failure": "The bed opens halfway and stops. You and the guest agree it is a very good sofa with a bit of bed on it.",
            "failure": "The frame snaps shut on your sleeve and you are trapped like a sandwich filling for several minutes. The guest takes a photo.",
            "critical_failure": "The bed springs open, folds back and swallows you, cushions and all. The guest sits down on it to wait for you and finds it very comfy.",
            "deadly": "Folded away for good inside a sofa bed",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"stress": "+S", "health": "-S", "social": "+XS"},
            "money_gained": {"critical_success": 5},
        },
        {
            "label": "Read the instructions",
            "description": "There must be a label somewhere.",
            "critical_success": "You find a label that reads 'Lift first, then pull'. You do exactly that and the bed behaves like a dream.",
            "success": "A faded diagram explains the trick. The bed opens easily and you feel quietly clever.",
            "mild_success": "The instructions are in four languages and mostly a diagram of a smiling man. It helps a little.",
            "mild_failure": "The label is stuck under the mattress. You tear it and learn only the word 'warning'.",
            "failure": "The instructions are for a different model and the bed does something rude in response.",
            "critical_failure": "You follow the diagram exactly. It was upside down, and the bed folds into a very small box.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+S"},
        },
        {
            "label": "Offer the guest the floor",
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "{pet} sleeps beside the guest all night, and they declare it the best bed they've ever had.",
                    "failure": "{pet} claims the best cushion and the guest sleeps in a coat with {pet} on their head.",
                }
            ],
            "description": "With a lot of cushions. Lots.",
            "critical_success": "The guest loves the cushion nest, calls it a fort and sleeps like a king. You are praised as a host of rare imagination.",
            "success": "The floor is warm, the cushions are plentiful and the guest is perfectly happy.",
            "mild_success": "The guest is polite about the carpet. In the morning they say they slept 'fine' in a flat voice.",
            "mild_failure": "The cushions slide apart in the night and the guest wakes up on a bare floorboard.",
            "failure": "Next door's cat gets in, claims the best cushion and the guest sleeps in a coat with a tabby on their head.",
            "critical_failure": "The guest wakes up with a crick in their neck and a cat at each ear. Neither cat lives here. They leave early with a very dignified goodbye.",
            "checks": {"social": 1},
            "effects": {"social": "-XS", "stress": "-S"},
        },
        {
            "label": "Give up your own bed",
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} agrees to the sofa too, and you whisper and giggle all night. The guest sleeps like a queen.",
                    "failure": "{partner} did not agree to this, and says so from your end of the sofa until three.",
                }
            ],
            "description": "A noble sacrifice.",
            "critical_success": "The guest is so touched they leave a card, a bottle of something nice and a promise to take you out to dinner.",
            "success": "You take the sofa and wake up with only a mild ache. The guest thanks you at length.",
            "mild_success": "You sleep badly but the guest sleeps well, and you decide that is probably worth it.",
            "mild_failure": "You wake up with a spring pressed into your back like a small cold finger.",
            "failure": "You sleep on the sofa which sags in the middle and tips you onto the floor at three in the morning.",
            "critical_failure": "The sofa fold-out unfolds itself in the night. You wake up inside it with a cushion on your head and a very deep ache.",
            "checks": {"health": 1},
            "effects": {"social": "+M", "health": "-S", "happiness": "+S"},
        },
    ],
}
