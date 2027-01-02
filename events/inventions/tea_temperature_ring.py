# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_invent_tea_temperature_ring [inventions/after_invent_tea_temperature_ring.py]: drink_it_now on a loss (in 2 to 8 days)
# --- End of story links ---

# The Tea Temperature Ring

EVENT = {
    "id": "invent_tea_temperature_ring",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Tea Temperature Ring",
    "description": (
        "You have made a ring that glows green when a cup of tea reaches the perfect drinking "
        "temperature. Until then it glows red, and when the tea is stone cold it makes a small "
        "disappointed noise.\n\n"
        "You have a mug of tea in front of you. The ring is red. You are very thirsty."
    ),
    "options": [
        {
            "label": "Wait for the green",
            "description": "Be patient.",
            "critical_success": "The ring turns a glorious bright green and the tea is the best you have ever had. You feel quietly wise and a bit pleased with yourself.",
            "success": "At the green glow you take a sip. It is perfect. The ring seems proud.",
            "mild_success": "The tea is good, and the ring flickers between green and yellow, but you don't mind.",
            "mild_failure": "You wait so long that the tea goes lukewarm and the ring makes its small sad noise.",
            "failure": "You spend too long watching the glow and the tea goes cold. The ring sighs.",
            "critical_failure": "The ring gets confused and glows green for a boiling mug. You burn your tongue.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "invent_self_stirring_mug"}]},
                    "success": "The self-stirring mug whirls, the ring glows green, and for once your two inventions agree. Perfect.",
                    "failure": "The mug stirs it stone cold while you watch the ring. The ring blames the mug.",
                    "critical_failure": "The mug and the ring have a fight. You get the tea down your front.",
                }
            ],
        },
        {
            "label": "Pitch it at a tea shop",
            "description": "Some people are very fussy about tea.",
            "critical_success": "A famous tea room buys fifty rings and displays you on a poster. You are named Honorary Brewer.",
            "success": "The owner loves it and orders a dozen. The profit is as warm as the tea.",
            "mild_success": "She likes it but says her customers prefer to burn their tongues in the traditional way.",
            "mild_failure": "The ring glows red at the owner's own tea. She takes this personally.",
            "failure": "The ring turns green at a cup of cold gravy, and you have to leave.",
            "critical_failure": "The ring sets off a very loud sad noise in a silent tea room. Everyone stares.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "super_kettle_lullaby"}],
                        "not_happened": [
                            {
                                "event": "super_kettle_lullaby",
                                "option": "unplug_it_properly_from_the_wall",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "You mention your kettle that sings at 3am. The owner orders a dozen rings and asks to hear it.",
                    "failure": "The ring glows green at the sound of a kettle humming. Yours. It has followed you.",
                }
            ],
        },
        {
            "label": "Test it on other drinks",
            "description": "Science demands more data.",
            "critical_success": "You discover the ring is accurate for coffee, soup and hot chocolate. It also tells when your toast is ready to eat.",
            "success": "The ring handles coffee brilliantly and you celebrate with a hot chocolate.",
            "mild_success": "It works on most things, but soup sets it off in a mild panic.",
            "mild_failure": "It makes a noise at the cocoa that sounds very rude.",
            "failure": "It glows green for a bowl of cereal and you have to eat cold milk with warm feelings.",
            "critical_failure": "It glows green in a bath, which turns out to be the wrong sort of warm.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Drink it now",
            "description": "Red or not, you need tea.",
            "critical_success": "The tea happens to be perfect despite the ring, and you laugh in its little face. You feel like a rebel.",
            "success": "You drink it a bit hot but very happily. The ring glows an embarrassed orange.",
            "mild_success": "It is a touch too warm, but you enjoy it anyway.",
            "mild_failure": "It is scalding. You hop around the kitchen for a minute.",
            "failure": "You burn your tongue and the ring glows green, as if it is laughing at you.",
            "critical_failure": "You spill the tea on your lap and the ring makes a noise that sounds like laughter.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
    ],
}
