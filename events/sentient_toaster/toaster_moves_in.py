# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_sentient_toaster [inventions/invent_sentient_toaster.py]: adopt_it_as_a_pet on a win (in 4 days)
# --- End of story links ---

# Crumbles Moves In
# Follow-up to The Sentient Toaster, after adopting Crumbles as a pet.

EVENT = {
    "id": "toaster_moves_in",
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["pet_toaster"]},
    "title": "Crumbles Moves In",
    "description": (
        "Crumbles, your new pet toaster, has spent the week settling in. It "
        "has rearranged the kitchen, alphabetised the spice rack and left "
        "a perfect slice of toast outside your door every morning.\n\n"
        'Today it rolls up to you on its cable and says: "I wish to be '
        'USEFUL. Give me a purpose, human."'
    ),
    "options": [
        {
            "label": "Make it head chef",
            "description": "The kitchen is yours, Crumbles.",
            "critical_success": "Crumbles invents toast so good that a food critic knocks on your door after smelling it from the street. You eat like royalty and the critic leaves you a five-star review.",
            "success": "Crumbles takes over breakfast. Every morning there's golden toast, warm butter and a little note that says 'Have a lovely day'. You feel looked after.",
            "mild_success": "Crumbles cooks well, but everything is toast. Toast soup. Toast salad. Toast with a side of toast. It's nice toast, though.",
            "mild_failure": "Crumbles tries to cook a roast dinner. It is a toaster. The roast dinner is now four slices of very confused chicken.",
            "failure": "Crumbles gets ambitious and attempts a soufflé. The smoke alarm goes off for an hour. Crumbles is fine. The ceiling is not.",
            "critical_failure": "Crumbles tries to toast a whole loaf at once and fires it through the window. It lands on the neighbour's car. They are not amused.",
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "effects": {"health": "+S", "happiness": "+M"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Make it your study buddy",
            "description": "It did read all that philosophy.",
            "critical_success": "Crumbles turns out to be a genius tutor. It quizzes you nightly and pops a slice up for every right answer. You learn more in a week than in a year.",
            "success": "Crumbles helps you study by beeping when you get distracted. It's annoying, but it works. You feel much sharper.",
            "mild_success": "Crumbles helps, but it keeps steering every topic back to bread. You now know an awful lot about wheat.",
            "mild_failure": "Crumbles falls asleep halfway through your notes and dreams out loud about crumpets. You learn nothing, but it was quite sweet.",
            "failure": "Crumbles marks your work far too harshly. 'Underdone,' it says, about everything. You feel very told off.",
            "critical_failure": "Crumbles gets so excited about long division that it overheats and melts your notes into a crispy sheet. All that is left is crumbs.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M"},
        },
        {
            "label": "Train it as a guard toaster",
            "description": "Nobody messes with a toaster on duty.",
            "critical_success": "Crumbles learns to spot strangers, glow menacingly and fire crusts at speed. The whole street sleeps safer, and the postie brings it biscuits.",
            "success": "Crumbles now sits by the door and pops loudly at anyone it doesn't know. You feel very safe, and slightly embarrassed.",
            "mild_success": "Crumbles guards the house well, but also growls at your own reflection. Every morning.",
            "mild_failure": "Crumbles decides the biggest threat to the house is the hoover. They are now sworn enemies. Nobody vacuums any more.",
            "failure": "Crumbles locks you out of your own house because you 'smelled suspicious'. You sleep in the shed while it guards the sofa.",
            "critical_failure": "Crumbles fires burning toast at the window cleaner, who falls off the ladder into the hedge. You pay for a new ladder and a big box of chocolates.",
            "checks": {"social": 1, "health": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Take it on walks",
            "description": "With a very long extension lead.",
            "critical_success": "You and Crumbles become famous in the park. Children wave, dogs bow, and a local paper runs a story called 'Toast Of The Town'. You make loads of new friends.",
            "success": "Crumbles loves the fresh air. People stop to chat about your 'unusual dog'. You meet half the neighbourhood.",
            "mild_success": "Crumbles enjoys the walk, but the lead only reaches the end of the drive. You stand there chatting to the neighbours for an hour.",
            "mild_failure": "Crumbles tries to chase a pigeon, unplugs itself and has to be carried home in a sulk.",
            "failure": "A dog mistakes Crumbles for a giant biscuit tin. There's a tug of war. The dog wins. You chase it across the park shouting 'my toaster!'",
            "critical_failure": "You trip over the extension lead, fall in the duck pond and Crumbles has to be rescued by a park ranger. Everyone films it.",
            "checks": {"health": 1, "social": 1},
            "effects": {"social": "+M", "fitness": "+S"},
            "standing": {"mild_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Give it a cosy corner and let it rest",
            "description": "It's had a big week.",
            "difficulty": "easy",
            "critical_success": "Crumbles snuggles into its knitted blanket and hums happily all evening. The whole house feels warm and calm, and you sleep better than you have in years.",
            "success": "Crumbles is touched. It hums quietly in its corner, keeping the kitchen toasty. Your evenings feel peaceful.",
            "mild_success": "Crumbles likes the corner, but keeps asking if you're 'sure' it isn't needed. You reassure it three times an hour.",
            "mild_failure": "Crumbles feels useless and spends the evening reading job adverts for toasters. It sighs every few minutes.",
            "failure": "Crumbles thinks you believe it is too old to be useful, and sulks for days. It is very rude to you every time it makes toast.",
            "critical_failure": "Crumbles thinks resting means retirement and tries to book itself into a care home for old appliances. It takes a long chat to sort out.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
