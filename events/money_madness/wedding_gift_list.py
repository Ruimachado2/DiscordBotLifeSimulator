# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_goat_sitting [money_madness/goat_sitting.py]: buy_the_goat on a win (in 5 to 12 days)
# --- End of story links ---

# The Wedding Gift List

EVENT = {
    "id": "money_wedding_gift_list",
    "stages": ["young_adult", "adult"],
    "title": "The Wedding Gift List",
    "description": "A friend is getting married and the list of presents they want has arrived. It has one item: 'a single, medium-sized goat'. There is a link and a very detailed page about looking after goats.\n\nThe cheapest thing on it is a bucket.",
    "options": [
        {
            "label": "Buy the goat",
            "description": "Be generous, within reason.",
            "critical_success": "The goat is so loved that you are named godparent. The couple pay you back in cake and gratitude.",
            "success": "The goat is a hit. It is best man by the end of the night.",
            "mild_success": "You buy a goat. It is very goaty. They love it.",
            "mild_failure": "The goat is fine but you cannot afford the bow tie.",
            "failure": "The goat is much bigger than medium. It is also sad.",
            "critical_failure": "The goat arrives at the wrong house and eats a wedding cake that was not yours. You get the bill.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "social": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Buy the bucket",
            "description": "A bucket for a goat.",
            "critical_success": "The couple hang the bucket on the wall as a 'symbol'. You get a small speech.",
            "success": "The bucket is such a hit that guests fill it with money for the happy couple, in your name.",
            "mild_success": "The bucket is used for ice and the party loves it.",
            "mild_failure": "The bucket is fine. Somebody says 'how thoughtful', not quite meaning it.",
            "failure": "The bucket arrives dented. The couple look at it for a long time.",
            "critical_failure": "The bucket is for a different goat. They have received two buckets and nothing else.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-XS", "social": "+S"},
        },
        {
            "label": "Make them a very detailed card",
            "description": "Cheap. Heartfelt. Possibly goat-shaped.",
            "critical_success": "The card is framed and kept for years. The goat is named after you.",
            "success": "The card is so funny that people ask to see it. Everyone at your table loves you.",
            "mild_success": "The card is warm and a bit silly. They put it on the mantelpiece.",
            "mild_failure": "The card looks like a potato. It is what it is.",
            "failure": "The card is signed in the wrong name. It is a very good card for someone else.",
            "critical_failure": "The card is eaten by the goat, on the day, in front of everyone. It is a sad and sticky end.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+M", "money": "-XS"},
        },
        {
            "label": "Say you are busy and do not go",
            "key": "say_you_have_a_clash_and_skip_it",
            "description": "Awkward, but cheap.",
            "critical_success": "You stay away and your friend lovingly sends you a photo of the goat in a hat.",
            "success": "You spend a lovely day doing nothing and nobody minds.",
            "mild_success": "You skip it and spend the day in peace.",
            "mild_failure": "You skip it and feel a little guilty at the cake.",
            "failure": "You skip it but your absence is noted by the whole family.",
            "critical_failure": "The wedding is shown live online, and so is your other 'plan', which turns out to be a very big hot tub.",
            "checks": {"happiness": 1},
            "effects": {"social": "-S", "stress": "-S", "money": "+XS"},
        },
        {
            "label": "Give them a speech as your present",
            "description": "Your last one went well.",
            "critical_success": "They declare it the best present on the list, goat included, and feed you all evening.",
            "success": "A warm, funny speech. Nobody misses the goat.",
            "mild_success": "It goes down well enough, though they did mention the goat.",
            "mild_failure": "You run long and the food goes cold.",
            "failure": "You give your old speech again, and forget to change the names.",
            "critical_failure": "You announce the couple are getting a goat. They aren't. You now have to buy one, or at least pay the delivery.",
            "effects": {
                "social": "+L",
            },
            "checks": {
                "social": 1,
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "wed_borrowed_speech",
                        "option": "read_it_anyway",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
