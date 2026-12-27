# The Sneeze Heard Round the World

EVENT = {
    "id": "net_viral_sneeze",
    "title": "The Sneeze Heard Round the World",
    "description": (
        "You meant to post a calm photo of your breakfast on Snapgram. "
        "Instead you posted a four-second video of yourself sneezing so "
        "hard that your toast flies into the ceiling fan.\n\n"
        "It has 11 million views. People are remixing it with orchestras. "
        "A cereal company wants to talk."
    ),
    "sets": {"flags": ["mood_viral"]},
    "options": [
        {
            "label": "Become the Sneeze Person",
            "description": "Lean in. Sneeze professionally.",
            "critical_success": "You sneeze the national anthem at a sold-out arena and a choir joins in. Your 'Bless You' range sells out in four minutes and a museum asks for a hoodie.",
            "success": "You launch a range of 'Bless You' hoodies. They sell out. You sneeze on command at a sold-out arena and get a standing ovation.",
            "mild_success": "The hoodies sell, but only in one size: extra small. You sneeze on command every weekend to shift the rest of the stock.",
            "mild_failure": "You sneeze on cue, but it's a small, polite sneeze. Your followers call it 'a betrayal' and half of them unfollow.",
            "failure": "You try to sneeze on a live stream for 90 minutes and can't. The comments simply say 'fraud'. A rival sneezer takes your crown.",
            "critical_failure": "You sneeze so hard on live TV that you fall off the stage into the orchestra pit. The tuba never recovers, and neither does your career.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"money": "+S", "social": "+L", "happiness": "+S"},
            "sets": {"personality": {"outgoing": "+1"}},
        },
        {
            "label": "Sign with the cereal company",
            "description": "Toast is out. Flakes are in.",
            "critical_success": "Your advert becomes the most-watched cereal advert in history. Crunch Comets name a new flavour after you: Bless You Berry.",
            "success": "You star in an advert for Crunch Comets, sneezing a perfect spoonful into a bowl. The cheque is enormous.",
            "mild_success": "You get the advert, but they cut your face out. Only the sneeze remains. The cheque is smaller, but still a cheque.",
            "mild_failure": "The advert is pulled after one day because your sneeze sounds 'too aggressive'. You're paid in a single crate of flakes.",
            "failure": "The contract makes you eat only Crunch Comets for a year. You now dream in marshmallow shapes.",
            "critical_failure": "You sneeze cereal over the director, the camera and a visiting executive. Your face is now printed on the box as a warning.",
            "conditions": {"social": {"min": 40}},
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "radio_jingle", "option": "write_a_banger", "outcome": "win"}
                        ]
                    },
                    "success": "They ask for a jingle too, having heard your Puddle FM one. You sneeze a perfect spoonful and hum over it. The cheque is enormous.",
                    "mild_failure": "They cut your face out and keep a tune that sounds suspiciously like your Puddle FM jingle.",
                },
            ],
        },
        {
            "label": "Delete everything and hide",
            "description": "Move to a cave. Grow a beard.",
            "critical_success": "You vanish so completely that the internet decides Sneeze Person was a myth. You live in peace, and your toast never flies again.",
            "success": "The internet forgets you in three days. You enjoy a peaceful life of anonymous toast.",
            "mild_success": "The internet mostly forgets you, but every few weeks someone at the bus stop says 'bless you' with a wink.",
            "mild_failure": "You delete everything, but the woman next door has already reposted it. She has 400 followers, and all of them are sharing it.",
            "failure": "Deleting it makes it MORE viral. There is now a documentary called 'Where Is Sneeze Person?'",
            "critical_failure": "You hide in a cave and get filmed by a nature documentary crew. Your sneeze echoes round the walls for nine seconds. It's even more viral.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Claim the fan did it",
            "conduct": "shifty",
            "description": "Blame the ceiling fan. It had it coming.",
            "critical_success": "The fan becomes a global star with a perfume, a book deal and a Christmas special. You take 15%, and it sends you a gentle thank-you breeze.",
            "success": "The fan gets its own account and 2 million followers. You are its beloved manager and take 15%.",
            "mild_success": "The fan gets 200,000 followers. You're its manager, but it insists on approving every post and spins dramatically when it disagrees.",
            "mild_failure": "People half believe you. The fan gets a few followers, you get a lot of comments saying 'suspicious', and nobody gets paid.",
            "failure": "Nobody believes you. The fan, however, is now more famous than you, and it won't return your calls.",
            "critical_failure": "The fan sues you for defamation and wins. It gets your toaster in the settlement and now posts daily videos of itself being happy.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+M", "social": "+S"},
        },
    ],
}
