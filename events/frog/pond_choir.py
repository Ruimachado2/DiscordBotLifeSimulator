# The Pond Choir

EVENT = {
    "id": "frog_pond_choir",
    "forms": ["frog"],
    "title": "The Pond Choir",
    "description": (
        "Every night at dusk, the frogs of the pond sing together. The "
        "choir leader, a huge old bullfrog called Maestro, has noticed "
        "you have an unusual voice.\n\n"
        "'You,' he croaks. 'Solo. Tonight.'"
    ),
    "options": [
        {
            "label": "Sing your heart out",
            "description": "This is your moment.",
            "critical_success": "The moon brightens, the stars lean closer and Maestro weeps openly. The choir carry you round the pond on a lily pad. You are a legend.",
            "success": "Your solo is so moving that the moon seems to glow brighter. Even the heron sheds a tear.",
            "mild_success": "Your solo is beautiful until the final note, which comes out as a hiccup. The pond claps politely, and Maestro gives you a nod. A small one.",
            "mild_failure": "Your voice cracks halfway through. The choir finish the song for you, very kindly and very loudly, to cover it up.",
            "failure": "You hit a note so high that every frog in the pond goes silent. Then they all hop away. Even Maestro.",
            "critical_failure": "A fly flies straight into your open mouth. You choke, croak a note that cracks a garden gnome, and Maestro bans you from the choir for life.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Sing a human song",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "frog_lily_pad",
                                "option": "make_friends_with_the_other_frogs",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "The support group, mostly former humans, know every word and come in on the chorus. The pond is still singing it a month later.",
                    "failure": "The Tuesday group sing along, badly. Maestro calls it 'croak and roll' and bans you all.",
                },
            ],
            "description": "Something they'll never have heard.",
            "critical_success": "Your croaky pop song tops the pond charts for nine weeks. Frogs hop over from three ponds away to hear it, and even Maestro admits it's catchy.",
            "success": "Your croaky pop song is a huge hit. The whole pond is still singing it a month later.",
            "mild_success": "The frogs love the chorus but not the verses. Every night they sing just the chorus, forty times, and you are slowly losing your mind.",
            "mild_failure": "The frogs don't get the song, but they politely croak along. It sounds like a washing machine full of gravel.",
            "failure": "Frogs don't understand pop music. Maestro calls it 'croak and roll' and bans it.",
            "critical_failure": "You pick a song that suddenly goes higher at the end. Frogs can't do that. Three of them faint, one falls in the water and Maestro calls it 'an act of war'.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Hum along at the back",
            "description": "Solos are overrated.",
            "critical_success": "Your hum is so perfectly in tune that it holds the whole choir together. Maestro calls you 'the backbone of the pond'. You're very pleased, quietly.",
            "success": "You blend in perfectly. It's peaceful, being one small voice in a big green choir.",
            "mild_success": "You blend in nicely, but the frog next to you hums a different song entirely. It's a lovely evening, just a bit confusing.",
            "mild_failure": "Maestro asks you to hum louder, then softer, then not at all. You spend the rest of the evening miming.",
            "failure": "Maestro hears you humming and gives you the solo anyway. You panic and burp.",
            "critical_failure": "Maestro hands you the solo. You panic, hum the theme from a quiz show and fall off your lily pad. The choir laughs until sunrise.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_frogs_in_wellies",
                                "option": "tip_them_out",
                            },
                        ],
                    },
                    "mild_failure": "A frog who was once tipped out of a wellington hums very angrily at you all night.",
                    "failure": "Another singer remembers being tipped out of your boot and shoves you forward. You panic and burp.",
                },
            ],
        },
        {
            "label": "Ask Maestro how to become human",
            "description": "He's old. He might know.",
            "critical_success": "'A kiss,' Maestro croaks, 'and I know just who.' You're given a name, an address and a map drawn in pond slime. Hope has never felt so damp.",
            "success": "'A kiss,' he says. 'Always a kiss. And a good attitude.' You feel hopeful for the first time in weeks.",
            "mild_success": "'A kiss,' Maestro croaks, then falls asleep before saying whose. It's something, at least.",
            "mild_failure": "Maestro tells you the secret in very old bullfrog language. All you catch is 'kiss' and 'cheese'. You're not sure about the cheese.",
            "failure": "'Why would you want to?' he asks, and you don't have a good answer.",
            "critical_failure": "Maestro laughs so hard at the question that the whole choir joins in. You spend the night being serenaded with a song called 'The Frog Who Thought'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Lead them in the Pond's anthem",
            "key": "member_pond_anthem",
            "description": "You've had to learn it for official parties.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "Every frog stands up straight, more or less. Maestro says he's never heard it done properly before.",
            "success": "You give the note and they all come in. No solo required of anybody.",
            "mild_success": "You manage the first verse and they carry you through the rest.",
            "mild_failure": "You've only learnt the version for formal dinners, which is very long.",
            "failure": "You start in the wrong key and the back row keeps going without you.",
            "critical_failure": "You sing the second verse, which hasn't been sung since the trouble. Maestro has to lie down.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
