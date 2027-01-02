# The Wi-Fi Name

EVENT = {
    "id": "rel_wifi_name_war",
    "faction": "neighbours",
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Wi-Fi Name",
    "description": (
        "You were putting the kettle on when the neighbours' phones lit up. "
        "{partner} has renamed the home Wi-Fi to 'Someone Has Not Done The "
        "Washing Up'. The password is now 'ItIsYou'.\n\n"
        "It is a quiet, very public sort of argument. Three houses can see it "
        "from the street."
    ),
    "options": [
        {
            "label": "Rename it back with something sweeter",
            "description": "Take the high road. Decorate it.",
            "critical_success": "You rename it 'Best Partner In The Street'. {partner} reads it from the sofa and blushes happily. The neighbours send over a card.",
            "success": "The new name makes {partner} laugh out loud and the dishes are washed within the hour. A truce, with a heart in it.",
            "mild_success": "The new name is sweet enough that {partner} smiles, and ignores the washing up for one more day.",
            "mild_failure": "The new name is a little too sweet and {partner} suspects a trap. You both sit very still.",
            "failure": "The router, confused by the change, goes offline for the evening. {partner} blames your 'excessive romance'.",
            "critical_failure": "You accidentally name it 'My Partner Is A Dream' and the whole street's phones show it. {partner} is mortified and refuses to be a dream.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Do the washing up right now",
            "description": "No words. Just a very clean sink.",
            "critical_success": "You scrub every pot, polish the taps and do the cutlery drawer for good measure. {partner} renames the Wi-Fi 'Hero Of The Kitchen' and kisses your cheek.",
            "success": "The sink is spotless in twenty minutes. {partner} renames the Wi-Fi to something ordinary and thanks you in a grumpy voice.",
            "mild_success": "You do most of the washing up and leave the roasting tin to soak. The Wi-Fi changes to 'Nearly'.",
            "mild_failure": "You wash up so fast that a plate breaks. The Wi-Fi is renamed 'Now We Need A Plate'.",
            "failure": "You do the washing up, but {partner} points out a mug you missed. The Wi-Fi is now 'The Mug'.",
            "critical_failure": "You flood the kitchen, and {partner} renames the Wi-Fi to 'Call A Plumber'. It doesn't even work for the plumber.",
            "checks": {"fitness": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S", "mild_failure": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Counter-rename it",
            "description": "You can change Wi-Fi names too.",
            "critical_success": "Your reply, 'You Left A Sock On The Stairs', is so funny that {partner} laughs till they cry and the war ends in a hug. The street votes it best Wi-Fi in town.",
            "success": "The two of you trade increasingly silly names all evening. By midnight it's 'Love Is A Router' and you have both forgotten what you were cross about.",
            "mild_success": "You swap some clever names. By bedtime you agree that nobody has won, and nobody has done the washing up.",
            "mild_failure": "Your counter-name is rude enough that a neighbour comments on it. {partner} is not impressed by the audience.",
            "failure": "{partner} changes the password to something you can't guess and you can't get online. You sit in the dark, too proud to ask.",
            "critical_failure": "Your rename gets sent to the entire road, and the neighbour in number nine replies. {partner} takes this as a betrayal.",
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "The two of you trade names all evening while {neighbour} holds up scores from the window. By midnight you've both got a ten.",
                    "mild_failure": "{neighbour} joins in from next door with a network called 'We Can All See This'.",
                    "failure": "{partner} changes the password and gives it to {neighbour} but not to you.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
        },
        {
            "label": "Ask for a proper talk",
            "description": "Face to face. No router involved.",
            "critical_success": "You sit down and talk for an hour, honestly and warmly. {partner} admits the Wi-Fi was a cry for attention and you admit the sink was too. You both feel lighter.",
            "success": "You have a calm talk and divide up the chores on a bit of paper. The Wi-Fi goes back to 'Home', and you both mean it.",
            "mild_success": "The talk goes fine. Nothing is solved but nobody has shouted, which is progress.",
            "mild_failure": "The talk turns into a list of old complaints. The Wi-Fi is renamed 'Further Discussion Required'.",
            "failure": "The talk goes round in circles and ends with {partner} going to bed early. The Wi-Fi is renamed 'Goodnight'.",
            "critical_failure": "The talk goes so badly that {partner} sleeps at their sister's. The Wi-Fi is now called 'Gone Out', with a full stop.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rel_thermostat_war",
                                "option": "couples_counselling",
                                "outcome": "win",
                                "within_days": 20,
                            }
                        ]
                    },
                    "success": "You use the counsellor's trick and say how the washing up makes you feel. The Wi-Fi goes back to 'Home' before the kettle boils.",
                    "failure": "You try the counsellor's trick. {partner} has a better one. The Wi-Fi is renamed 'I Feel Unheard'.",
                }
            ],
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+M"},
        },
    ],
}
