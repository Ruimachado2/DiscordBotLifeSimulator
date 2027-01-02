# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   towel_gone [home_life/towel_gone.py]: break_out_the_good_towel on a win (in 2 to 6 days)
#   towel_inspection [home_life/towel_inspection.py]: say_the_good_towel_is_being_washed on a loss (in 2 to 6 days)
# --- End of story links ---

# The Good Towels

EVENT = {
    "id": "home_guest_towels",
    # Drawn often: several stories branch from it.
    "weight": 10,
    "title": "The Good Towels",
    "description": "Visitors are coming. There is a towel in the airing cupboard that has not been used since 1998. It is fluffy, fragrant and kept in a plastic bag with a bow. In the family it is known simply as the Good Towel.\n\nThe visitors are staying one night. They are also, by all signs, quite damp people.",
    "options": [
        {
            "label": "Break out the Good Towel",
            "text_variants": [
                {
                    "conditions": {
                        "partner": [
                            "married",
                        ],
                    },
                    "success": "The guests say it's the best towel they've ever had. {partner} admits, quietly, that they've been using it on Sundays.",
                    "failure": "The Good Towel turns out to be mostly bows. {partner} says they did warn you, in 2014.",
                    "critical_success": "The guests are so impressed they write a poem about it. {partner} looks at you as if you are the most wonderful person alive.",
                },
            ],
            "description": "Open the bag. Face the consequences.",
            "critical_failure": "A guest wipes a muddy dog with the Good Towel. The towel does not survive. The family holds a short, silent service.",
            "failure": "The Good Towel turns out to be mostly bows and doesn't dry anything. Guests dry off with the tea towel instead and look at you with pity.",
            "mild_failure": "The Good Towel is rather scratchy and smells like a drawer. The guests are polite about it, in the way people are polite at funerals.",
            "mild_success": "The guests are impressed by the Good Towel, and so are you. It is, in fairness, a very good towel.",
            "success": "The guests say it's the best towel they've ever had. You feel proud in a way you can't explain.",
            "critical_success": "The guests are so moved by the Good Towel that they write a thank-you card. It is placed in the airing cupboard next to the bag.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Say the Good Towel is being washed",
            "conduct": "shifty",
            "description": "A lie as old as the towel itself.",
            "critical_failure": "A guest finds the Good Towel in the airing cupboard, still in its bag. The silence is longer than any towel.",
            "critical_failure_effects": {"social": -20},
            "failure": "You are caught in the lie by a child who says 'but it's right there'. You become the villain of the weekend.",
            "mild_failure": "Your excuse is wobbly. The guests accept it, but one of them checks the airing cupboard anyway.",
            "mild_success": "You hand over some perfectly decent ordinary towels and nobody says anything. A quiet win.",
            "success": "Your lie is so smooth that you almost believe it yourself. The guests leave happy and dry.",
            "critical_success": "You tell the lie with such flair that a guest offers to wash the Good Towel for you. You politely decline in a panic.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Buy new towels for the guests",
            "description": "Spend a bit to keep everyone happy.",
            "critical_failure": "You buy cheap towels that shed fluff like a frightened sheep. The guests leave covered in lint and with questions.",
            "failure": "The new towels are a strange colour that you can't name. They match nothing in the house.",
            "mild_failure": "The towels are fine, but you'd forgotten the guests could just have brought their own. A little annoyance for you.",
            "mild_success": "The towels are soft, cheap and exactly what's needed. The Good Towel stays in its bag.",
            "success": "You find a three-for-two deal and a pretty set. The guests think you're quite the host.",
            "critical_success": "The new towels are so good that you buy a second set for yourself. The Good Towel has been quietly demoted.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S", "stress": "-S"},
            "money_lost": {
                "critical_failure": "-S",
                "failure": "-S",
                "mild_failure": "-S",
                "mild_success": "-S",
                "success": "-S",
                "critical_success": "-S",
            },
        },
        {
            "label": "Hand out hand towels and a smile",
            "conduct": "honest",
            "description": "Brave. Slightly damp. Honest.",
            "critical_failure": "A guest drips all over the carpet and uses next door's dog as a backup. The dog had only popped in to say hello.",
            "failure": "The hand towels are too small and everyone ends up damp, sulking and wrapped in a tablecloth.",
            "mild_failure": "The guests make do and complain only in whispers. You can hear the whispers.",
            "mild_success": "The guests laugh, dry off with what they can and tell the story at dinner. It goes down well.",
            "success": "Your honesty wins them over. A guest says it's the most refreshing welcome in years.",
            "critical_success": "The guests say it's the most memorable stay they've ever had. They want to come again and bring their own towels, with a bow.",
            "checks": {"happiness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
    ],
}
