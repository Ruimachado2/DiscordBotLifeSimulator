# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_overnight_celebrity [internet_fame/after_net_overnight_celebrity.py]: delete_every_app on a win (in 2 to 8 days)
#   after_net_overnight_celebrity_badly [internet_fame/after_net_overnight_celebrity_badly.py]: delete_every_app on a loss (in 2 to 8 days)
# --- End of story links ---

# Famous Overnight

EVENT = {
    "id": "net_overnight_celebrity",
    "weight": 0.5,
    "title": "Famous Overnight",
    "description": (
        "You wake up with three million new followers. Nobody knows why. "
        "Not you, not the internet, not the journalists now camped outside "
        "your door.\n\n"
        "Your phone is so hot from notifications you could fry an egg on it. "
        "Somebody has already made a fan account for your left eyebrow."
    ),
    "options": [
        {
            "label": "Go live and lean into it",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_viral_sneeze"}]},
                    "success": "'It's the Sneeze Person!' says the chat. You've done this before, and you're charming, chaotic and watched by millions.",
                    "failure": "Your stream crashes, restarts on the ceiling and someone posts your sneeze over it. The comments ask where the toast went.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_dead_air",
                                "option": "talk_until_he_s_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've talked into a silence at Puddle FM before. Your stream is charming, chaotic and watched by millions.",
                    "mild_failure": "You open with the weather you can see, as you once did on the radio, and then a cat walks across the keyboard.",
                },
            ],
            "description": "Wave. Smile. Say something iconic.",
            "critical_success": (
                "You go live and say 'hello' in a way that changes the "
                "internet forever. Presidents follow you. Brands beg. "
                "Everyone on Earth knows your name and a big sponsorship "
                "deal lands before lunch."
            ),
            "success": (
                "Your stream is charming, chaotic and watched by millions. "
                "You're the main character of the internet for a week."
            ),
            "mild_success": (
                "The stream goes well until a cat walks across the "
                "keyboard. Half the viewers love it, half leave."
            ),
            "mild_failure": (
                "You freeze on camera and say 'um' for forty seconds. It "
                "becomes a meme, but not a kind one."
            ),
            "failure": (
                "Your stream crashes, then restarts with the camera pointed "
                "at your ceiling. The comments are brutal."
            ),
            "critical_failure": (
                "You sneeze, say the wrong word, and the entire internet "
                "unfollows you at once. Even your dentist blocks you. Socially, "
                "you no longer exist."
            ),
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-M"},
            "critical_success_effects": {"social": "=100", "money": 1000},
            "critical_failure_effects": {"social": "=0"},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Delete every app",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "net_viral_sneeze", "option": "delete_everything_and_hide"}
                        ]
                    },
                    "success": "You've deleted fame before. You know the drill: apps off, bath on. The journalists give up by teatime.",
                    "failure": "'Sneeze Person Vanishes AGAIN,' says the headline. The mystery keeps them on your lawn for three days.",
                }
            ],
            "description": "If you can't see it, it isn't happening.",
            "critical_success": (
                "You throw your phone in a drawer and discover birds, books "
                "and the sky. Your stress vanishes completely. The internet "
                "forgets you within a day and you don't even notice."
            ),
            "success": (
                "Peace and quiet. The journalists give up by teatime and you have a lovely bath."
            ),
            "mild_success": (
                "You delete everything, then reinstall one app 'just to check'. Half the calm."
            ),
            "mild_failure": (
                "The journalists start shouting questions through the "
                "letterbox instead. You hide behind the sofa."
            ),
            "failure": (
                "Your silence makes you even more famous. 'Where is the "
                "eyebrow person?' trends for three days."
            ),
            "critical_failure": (
                "The internet decides your silence means you've vanished "
                "forever. A memorial hashtag trends. Strangers leave flowers "
                "on your doorstep while you're still inside."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "critical_success_effects": {"stress": "=0"},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Sell merch immediately",
            "description": "Eyebrow mugs. Eyebrow hoodies. Eyebrows.",
            "critical_success": (
                "The eyebrow hoodie sells out in eleven seconds. A fashion "
                "house calls. You're making a fortune while you sleep."
            ),
            "success": (
                "The mugs fly off the virtual shelves. You make real money "
                "from a face you mostly didn't choose."
            ),
            "mild_success": (
                "The merch sells, but the factory prints your eyebrow upside "
                "down. Half the profit, a very confused fanbase."
            ),
            "mild_failure": (
                "You sell four mugs. One is returned with a note: 'not the eyebrow I remember'."
            ),
            "failure": (
                "A rival account sells cheaper fake merch faster. You're "
                "left with three hundred hoodies and a headache."
            ),
            "critical_failure": (
                "The merch has a typo that accidentally insults a small "
                "country. Their lawyers send a very large bill."
            ),
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "social": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "critical_success_effects": {"money": 3000},
            "critical_failure_effects": {"money": -200, "stress": 20},
        },
        {
            "label": "Post a humble explanation",
            "description": "'Hi, I'm just a normal person, please stop.'",
            "critical_success": (
                "Your post is so sincere that the internet collectively "
                "decides to be nice for a day. You make a hundred kind "
                "online friends and a few real ones."
            ),
            "success": (
                "People find it charming. The fuss dies down and you come "
                "out of it with some fans and less panic."
            ),
            "mild_success": (
                "The post is well received, though half the replies are just eyebrow emojis."
            ),
            "mild_failure": (
                "A typo turns 'please stop' into 'please shop'. The merch requests flood in."
            ),
            "failure": (
                "Nobody believes you're a normal person. Theories spread "
                "that you're a robot. Several are very detailed."
            ),
            "critical_failure": (
                "Your humble post is read aloud on the evening news in a "
                "dramatic voice. Your whole street now calls you 'Your "
                "Humbleness'."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "stress": "-S"},
            "critical_success_effects": {"social": 15},
            "critical_failure_effects": {"stress": 15},
        },
    ],
}
