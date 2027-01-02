# Ferry Karaoke

EVENT = {
    "id": "travel_ferry_karaoke",
    "title": "Karaoke on the Night Ferry",
    "description": (
        "The overnight ferry has a karaoke bar. The sea is very rough, the "
        "carpet is very sticky and the host, a man in a sequinned captain's "
        "hat, has just called your name.\n\n"
        "You did not put your name down. Everyone in the bar is clapping."
    ),
    "options": [
        {
            "label": "Sing a power ballad",
            "description": "Big notes. Big feelings. Big waves.",
            "critical_success": "Your ballad is so moving the sea calms down. The captain announces it over the loudspeakers. You get free dinner for life on this ferry line.",
            "success": "You sing it as loud as you can and the whole bar joins in. Strangers hug you.",
            "mild_success": "Pretty good, though the boat lurches during the big note and you sing into a fruit machine.",
            "mild_failure": "A big wave hits during the chorus. You finish the song on the floor.",
            "failure": "You hit the high note and three portholes crack. The bar goes silent.",
            "critical_failure": "You go for the key change, the boat lurches and you stumble backwards out of the bar door and over the railing.",
            "checks": {"happiness": 1, "health": 1},
            "difficulty": "hard",
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+L", "happiness": "+L"},
            "failure_effects": {"health": -25},
            "deadly": "Went overboard during the key change",
        },
        {
            "label": "Do a duet with the host",
            "description": "Share the spotlight. And the blame.",
            "critical_success": "You and the host sing a duet so perfect that he gives you his sequinned hat and retires on the spot. You're the new host.",
            "success": "A lovely duet. The host gives you a high five and a free drink.",
            "mild_success": "Fun, though the host keeps stealing your lines.",
            "mild_failure": "The host sings in a completely different key. You follow him into disaster.",
            "failure": "The host sings so badly the bar blames you. They boo.",
            "critical_failure": "The host gets seasick halfway through. On you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Hide in the toilets",
            "description": "They'll call someone else eventually.",
            "critical_success": "In the toilets you meet a lovely stranger hiding too. You talk all night. It's the start of a beautiful friendship.",
            "success": "They call the next name. You come out when it's safe.",
            "mild_success": "You escape, but the boat rocks so much you spend an hour clinging to a sink.",
            "mild_failure": "The host follows you into the toilets with the microphone. Everyone hears it.",
            "failure": "You get seasick in the toilets for the whole night.",
            "critical_failure": "The host leads the whole bar to the toilet door and they sing your song at you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_pensioner_cruise"}]},
                    "success": "You learned this one during the pensioners' mutiny. Sailors weep. Somebody asks if you knew Big Margaret, and buys you a drink.",
                    "failure": "You sing Big Margaret's version. An old sailor says those words are not fit for a ferry, and challenges you to a sea song contest.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_coach_trip",
                                "option": "lead_the_singalong",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The microphone work you did on the coach to Little Bracing pays off. Sailors weep.",
                    "failure": "It went down well enough on the coach. An old sailor says you sang it wrong and beats you in a sea song contest.",
                },
            ],
            "label": "Sing a sea shanty",
            "description": "Think about where you are. You are on a boat.",
            "critical_success": "Your shanty gets the whole ferry singing, crew included. The captain lets you steer the ship for a bit. You'll never forget it.",
            "success": "A rousing shanty. Sailors at the bar weep. Everyone on the ferry loves you.",
            "mild_success": "Good effort, though you only know the first verse and hum the rest.",
            "mild_failure": "Nobody knows the words but you. You sing all twenty-four verses alone.",
            "failure": "An old sailor says you sang it wrong and challenges you to a sea song contest. You lose.",
            "critical_failure": "Your shanty summons an actual storm. The ferry docks four hours late. Everyone knows it was you.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
        },
    ],
}
