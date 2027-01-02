# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_egg_and_spoon_final [school/egg_and_spoon_final.py]: any option (in 50 to 110 days)
# --- End of story links ---

# The Engraved Spoon
# Priya from the egg and spoon final turns up again.

EVENT = {
    "id": "school_priya_engraved_spoon",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {"event": "school_egg_and_spoon_final", "outcome": "any", "in_days": [50, 110]},
    "title": "The Engraved Spoon",
    "description": "Someone taps you on the shoulder in the supermarket. It's Priya, from the Sports Day egg and spoon final.\n\nShe still has the spoon. It has been polished. She has also put an egg in your basket.",
    "options": [
        {
            "label": "Race her down the cereal aisle",
            "description": "Here. Now. No warm-up.",
            "critical_success": "You win so easily that the manager announces it over the shop speakers. Priya hands you the engraved spoon for keeps.",
            "success": "You only just beat her, by the porridge. She laughs like she did not know she could, and you swap numbers.",
            "mild_success": "A draw, by the crackers. You agree it needs a third race, some day.",
            "mild_failure": "Your egg rolls under the freezers. Priya waits politely while you look for it.",
            "failure": "You take out a whole pyramid of cereal boxes and she finishes without looking back.",
            "critical_failure": "Your egg lands on the manager. You are both barred, and Priya says it was worth it.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": {"event": "school_egg_and_spoon_final", "option": "eat_the_egg"}
                    },
                    "success": "You win without eating a single thing, and Priya says she has been waiting years to see you manage it.",
                    "failure": "Halfway down the aisle you get peckish. Priya has never seen anyone do it twice.",
                    "mild_failure": "Priya will not let you hold the egg unsupervised, after last time, and the race never really starts.",
                }
            ],
        },
        {
            "label": "Catch up over a coffee",
            "description": "Talk about anything except spoons.",
            "critical_success": "Two hours fly by. It turns out she spent years thinking you let her feel important that day, and she never forgot it.",
            "success": "She is funny, sharp and only mentions the race four times.",
            "mild_success": "A nice coffee, slightly spoiled by her asking for a signed statement about the result.",
            "mild_failure": "Neither of you can remember anything else you had in common.",
            "failure": "She brings out a scrapbook of the race. It is long.",
            "critical_failure": "You mix up who won. She leaves before the coffee arrives.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Pretend you're somebody else",
            "conduct": "shifty",
            "description": "'Sorry, never held a spoon in my life.'",
            "critical_success": "She believes you completely, and you get away with a free egg.",
            "success": "She squints, apologises and moves along to frozen peas.",
            "mild_success": "She goes, but looks back twice.",
            "mild_failure": "She produces the school photo. It is definitely you.",
            "failure": "She follows you round the shop saying your full name.",
            "critical_failure": "Your mum appears and says it loudly, with your middle name.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "stress": "+XS"},
        },
    ],
}
