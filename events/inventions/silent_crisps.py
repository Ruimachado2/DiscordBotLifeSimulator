# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   invent_silent_supper [inventions/silent_supper.py]: give_them_to_a_library on a big win (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# The Silent Crisp

EVENT = {
    "id": "invent_silent_crisps",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Silent Crisp",
    "description": (
        "After three years in the shed, you have invented a crisp that makes no noise at all. "
        "You can eat a whole bag in a library, a cinema or a funeral.\n\n"
        "There is one problem. Without the crunch, nobody can tell they are eating them. "
        "Early testers have eaten eleven bags each and feel 'a bit confused'."
    ),
    "options": [
        {
            "label": "Pitch them to cinemas",
            "description": "Peace for everybody.",
            "critical_success": "Cinemas worldwide sign up. You are called 'the saviour of the quiet row' and you sleep on a pile of money.",
            "success": "A big cinema chain buys a year's supply. The first screening is blissfully silent.",
            "mild_success": "A small cinema buys a box. The audience says it's nice, though one man asks for the crunch back.",
            "mild_failure": "The cinema manager eats a bag and thinks it's empty. He sends it back.",
            "failure": "The test screening fails when people can't tell if they've finished the bag. A lot of folk go home hungry.",
            "critical_failure": "A whole row eats sixty bags without noticing, then needs a lie-down. The cinema bans you politely.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Add a crunch sound back in",
            "description": "A tiny speaker in every packet.",
            "critical_success": "The speaker crunch is so satisfying it becomes the selling point. 'Silent crisps that sound loud' wins an award.",
            "success": "The little speaker works nicely. Testers say it's like crisps, but optional.",
            "mild_success": "The speaker crunches, a bit tinny, but it does tell you when you're eating.",
            "mild_failure": "The speaker only crunches when you open the bag. Nobody understands it.",
            "failure": "The speaker crunches at random hours. Your fridge is haunted by a faint, hungry noise.",
            "critical_failure": "The speakers short out and play a tiny cheer every bite. You are woken by a cheer from the bin.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Eat them yourself in secret",
            "description": "Strictly for research purposes.",
            "critical_success": "You discover you can eat them during any meeting without detection. You are the calmest employee for miles.",
            "success": "A glorious weekend of silent snacking. Your stress melts away like cheese.",
            "mild_success": "A nice snack, though you lose track and eat the whole stash.",
            "mild_failure": "You eat so many you feel a bit queasy. The lack of noise doesn't help you stop.",
            "failure": "You finish the lot and have a worrying dream about a very quiet field of potatoes.",
            "critical_failure": "You eat ten bags in the dark and wake up without remembering. The shed looks suspiciously empty.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_silent_supper",
                                "option": "cater_the_whole_thing",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You learnt proper technique at the librarians' supper. A glorious weekend "
                    "of silent snacking.",
                },
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You discover you can eat them anywhere without detection. You are the calmest person for miles.",
                },
            ],
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Give them to a library",
            "conduct": "kind",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_silent_supper",
                                "option": "cater_the_whole_thing",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "They remember the supper. A librarian silently pencils you in for next "
                    "year.",
                },
                {
                    "conditions": {
                        "flags": [
                            "wanted_librarians",
                        ],
                    },
                    "mild_success": "The librarians take the crisps and keep looking at your name on their card.",
                    "success": "You leave the box on the desk and back away. They eat one, in silence, and nod. It's noted in your favour.",
                    "failure": "A librarian eats one without a sound, then slides your laminated card across the desk without a sound either.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_library_fine",
                            },
                        ],
                    },
                    "success": "The librarians love them. One of them recognises your name from a very old book about moss, and kindly says nothing. Silently.",
                },
            ],
            "description": "A very small gift, but a lovely one.",
            "critical_success": "The librarian cries with joy. A plaque with your name goes up and the library has a ten-year supply.",
            "success": "The librarians love them. Your name is mentioned at the next quiet meeting.",
            "mild_success": "A few readers munch happily. The librarian gives you a gentle, shushing smile.",
            "mild_failure": "A reader eats forty bags and the librarian asks you to take them back.",
            "failure": "A child asks why the crisps do not crunch, and it becomes a long and difficult talk.",
            "critical_failure": "A librarian eats a bag with her hands and gets grease on a rare book. You are banned for a year.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
