# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_milk_request [alien_abduction/alien_milk_request.py]: argue_about_milk_first_or_last on extreme success (in 1 to 3 days)
# --- End of story links ---

# The Tea Tasting

EVENT = {
    "id": "alien_tea_tasting",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Tea Tasting",
    "description": (
        "A beam of light drops a very polite alien into your kitchen. It "
        "has read about 'a nice cup of tea' and is deeply suspicious that "
        "anything this simple could cure so many things.\n\n"
        "It has set up a tiny notebook and is waiting for you to make one."
    ),
    "options": [
        {
            "label": "Make a proper cup of tea",
            "key": "make_it_a_proper_brew",
            "description": "Warm the pot, wait, do it right.",
            "critical_success": "The alien sips, weeps quietly and declares tea the best invention of any planet. It leaves you a glowing teapot that always stays warm.",
            "success": "The alien sips, nods slowly and writes 'correct' in its notebook three times. You feel very proud of the pot.",
            "mild_success": "The alien finds it 'warm, brown and unexpectedly fine'. It asks for another and you both sit in friendly silence.",
            "mild_failure": "You forget to warm the pot and the alien writes 'tepid' in its notebook. It underlines the word twice.",
            "failure": "The tea is left so long it goes black and the alien's tongue turns blue for a moment. It is very polite about it, which is somehow worse.",
            "critical_failure": "You use salt instead of sugar and the alien documents your whole species as 'cruel, but hospitable'. The review goes up on its home planet.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "critical_success_sets": {"flags": ["item_ever_glowing_teapot"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_noise_sugar",
                                "option": "invite_it_in_for_a_brew",
                                "outcome": "win",
                            }
                        ]
                    },
                    "critical_success": "The alien sips, weeps a single tear and says the neighbour in the slippers was right about you. It awards the pot a medal.",
                    "success": "The alien nods. 'The one with the slippers said you were good with a mug,' it says, and writes 'correct' three times.",
                    "failure": "The tea is stewed. The alien makes a note to have words with the one in the slippers, who recommended you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_noise_sugar",
                                "option": "lend_it_what_you_ve_got",
                                "outcome": "win",
                            }
                        ]
                    },
                    "critical_success": "The alien sips, weeps a single tear and says the neighbour in the slippers was right about you. It awards the pot a medal.",
                    "success": "The alien nods. 'The one with the slippers said you were good with a mug,' it says, and writes 'correct' three times.",
                    "failure": "The tea is stewed. The alien makes a note to have words with the one in the slippers, who recommended you.",
                },
            ],
        },
        {
            "label": "Argue about milk first or last",
            "description": "The only real question.",
            "critical_success": "Your argument is so clear the alien changes sides, writes about it and starts a lively, friendly argument about milk across three star systems.",
            "success": "You make a strong case. The alien is convinced, thanks you and leaves, still muttering about milk.",
            "mild_success": "You trade points for an hour. Neither of you moves, but it is the best chat you've had all week.",
            "mild_failure": "The alien asks if there is a third option and you spend forty minutes realising you do not know.",
            "failure": "You lose the argument to a being who has had tea for eleven minutes. Your pride takes a small knock.",
            "critical_failure": "The alien takes the milk-last side, tells the nosy neighbour and you are loudly corrected across the garden fence for a week.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "stress": "+S"},
        },
        {
            "label": "Serve it a biscuit with the tea",
            "description": "Dipping it is the real test.",
            "critical_success": "The alien dips it perfectly on the first go, then calls the biscuit the 'second greatest thing in the universe'. It leaves behind a thank-you gift of fifty pounds.",
            "success": "The alien dips, the biscuit does not break and a small gasp fills the room. It is a very good moment.",
            "mild_success": "The biscuit gets a bit soggy but the alien is delighted all the same and eats the crumbs from the cup.",
            "mild_failure": "The biscuit drops into the tea. The alien looks at you, then at the cup, and slowly writes 'tragedy'.",
            "failure": "The alien dips it for twelve seconds and the biscuit turns into a sad brown mush. You wash up in silence.",
            "critical_failure": "The alien eats the whole packet, the packaging and a corner of the table. You have to buy more biscuits and a new tablecloth.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+S", "money": "-S"},
            "critical_success_effects": {"money": 50},
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "critical_success": "It is one of your own biscuits. The alien holds it up to the light, bows to it and asks if it may stand for election on your behalf.",
                    "success": "It is one of your own biscuits, made for dipping. It does not break, and a small gasp fills the room.",
                    "failure": "Even your own biscuit cannot survive twelve seconds in tea. You take it personally.",
                }
            ],
        },
        {
            "label": "Tell it tea isn't a cure for everything",
            "conduct": "honest",
            "description": "Honest, which is rare for a kitchen.",
            "critical_success": "The alien thanks you for being honest and says no one has ever told it that. It leaves a warm letter praising your kindness, to show to local officials.",
            "success": "The alien is relieved to hear it and writes it down. Over a second cup you both agree that tea is only a very good start.",
            "mild_success": "The alien looks a bit let down but takes it well and finishes its cup anyway.",
            "mild_failure": "The alien insists you are wrong and quotes a textbook. You do not have the energy to fight a textbook.",
            "failure": "The alien is crushed. It spends an hour looking sadly out of the window and you feel you have ruined a nice day.",
            "critical_failure": "The alien tells you it has decided to rebuild its whole culture around your honesty. A very large delegation arrives by tea time.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
