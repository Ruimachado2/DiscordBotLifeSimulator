# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   twilight_marrow_rematch [twilight/marrow_rematch.py]: enter_your_marrow, spy_on_dennis_s_marrow on a loss (in 3 to 9 days)
# --- End of story links ---

# The Village Show Marrow

EVENT = {
    "id": "twilight_marrow_show",
    "stages": ["senior"],
    "weight": 1,
    "title": "The Village Show Marrow",
    "description": (
        "You have grown a marrow. It is the size of a small dog and has "
        "reached a state of calm you rarely see in vegetables.\n\n"
        "The village show is on Saturday. Dennis from number nine has "
        "entered a marrow too. His has been seen coming out of the shed at "
        "night with a tiny blanket."
    ),
    "options": [
        {
            "label": "Enter your marrow",
            "description": "Let it speak for itself.",
            "critical_success": "Your marrow takes the gold rosette and a standing ovation. The vicar calls it 'a triumph of patience'.",
            "success": "It wins second place, behind a marrow that looks suspiciously like a large courgette in a wig.",
            "mild_success": "You are given a Highly Commended card and a slice of cake. A good day.",
            "mild_failure": "Your marrow is judged 'a bit much' and sits in the corner looking hurt.",
            "failure": "It rolls off the table in the middle of the speeches and flattens a trestle.",
            "critical_failure": "The marrow splits open in front of the whole village. Dennis says how sorry he is, trying very hard not to smile.",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_pulled_off"]},
                    "success": "It wins second place. The judge says it reminds him of a famous marrow that vanished, and looks at you for a very long time.",
                    "critical_success": "Best in show. Nobody can prove it is a descendant of The Marrow. Gary weeps openly by the tombola.",
                    "failure": "It rolls off the table mid-speech. 'Careful,' says someone, 'we know what happens to marrows around you.'",
                },
            ],
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Spy on Dennis's marrow",
            "description": "Know your rival.",
            "critical_success": "You see Dennis's secret and use it kindly. You win, and Dennis asks if you'd like to share a shed.",
            "success": "You learn that Dennis feeds his marrow tea and soft jazz. You try it. It helps.",
            "mild_success": "You get a good look at his marrow, which glares back.",
            "mild_failure": "You are spotted in the hedge and have to pretend you are birdwatching.",
            "failure": "A passing child asks loudly why you are in a hedge.",
            "critical_failure": "You fall out of the hedge into Dennis's little plant box, with its glass lid. He gives you a tea towel and a long, quiet look.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Make marrow chutney instead",
            "description": "Don't waste good food.",
            "critical_success": "The chutney is so good that the whole village queues at your gate with jars. You sell out in an hour.",
            "success": "You make twelve jars and every one is delicious. A few go to the show stall.",
            "mild_success": "It is perfectly nice chutney, though there is a lot of it.",
            "mild_failure": "You make so much chutney the kitchen smells like a vinegar factory for a week.",
            "failure": "The chutney does not set. You have a sort of marrow soup in jars.",
            "critical_failure": "The pan boils over, makes a mess of the cooker and spoils your mood.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "money": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Give it to the vicar",
            "description": "A gift for the harvest table.",
            "critical_success": "The vicar blesses the marrow, the harvest table and you. The warmth lasts for weeks.",
            "success": "The vicar is thrilled and puts the marrow in the best spot. You get a nod during the hymns.",
            "mild_success": "The marrow goes on the table, with a note that says 'donated by a nice person'.",
            "mild_failure": "The vicar thanks you and asks politely what he's supposed to do with it.",
            "failure": "The marrow is mistaken for a bomb and removed by a very worried man from the church.",
            "critical_failure": "The marrow is accidentally auctioned for charity at one pound and Dennis buys it.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_last_duel"]},
                    "success": "The vicar is thrilled. He says it's nice to see you give something up without a contest, after that last one with your old rival.",
                    "failure": "The marrow is mistaken for a bomb. After your last great contest, the village assumes you're up to something.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Have the Gym Chads carry it in",
            "description": "A marrow deserves an entrance.",
            "conditions": {"flags": ["item_gym"]},
            "critical_success": "Four Chads bear it in on their shoulders while Big Winston sobs. The judges stand up. First prize, and Dennis applauds.",
            "success": "The marrow arrives like royalty. It wins first place just by looking so grand.",
            "mild_success": "They carry it in beautifully and put it on the wrong table. It wins a cake category.",
            "mild_failure": "Tiny Desmond hugs it for luck. It now has a dent shaped like Tiny Desmond.",
            "failure": "They do a celebratory lift before the judging. The marrow goes through the marquee roof.",
            "critical_failure": "Bernadette tests its ripeness with her elbows. There is chutney on the vicar.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
