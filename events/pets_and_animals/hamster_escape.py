# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_hamster_list [pets_and_animals/hamster_list.py]: tell_your_brother (in 3 to 10 days)
# --- End of story links ---

# The Hamster's Escape Plan

EVENT = {
    "id": "pet_hamster_escape",
    "title": "The Hamster's Escape Plan",
    "description": (
        "Cleaning out your little brother's hamster cage, you find some tiny secret plans hidden under the sawdust. They show the house, the garden and an arrow pointing to the airport.\n\nThe hamster, Gerald, is watching you and keeping very still. He has a tiny rucksack."
    ),
    "stages": ["teen"],
    # Once he's got away, there's no hamster in the cage to plot.
    "conditions": {
        "not_happened": [
            {"event": "pet_hamster_escape", "option": "help_him_escape", "outcome": "win"}
        ]
    },
    "options": [
        {
            "label": "Help him escape",
            "conduct": "kind",
            "description": "Every hamster deserves a dream.",
            "critical_success": "Gerald's plan works perfectly. A week later you get a postcard from a beach, signed with one tiny paw print. You feel like a hero.",
            "success": "You open the back door at midnight. Gerald salutes and vanishes into the night. Your brother is told he 'went to a farm'.",
            "mild_success": "Gerald gets as far as the end of the garden and sets up a small, happy life in the compost heap.",
            "mild_failure": "Gerald is caught by the cat at the fence. He's fine, but deeply embarrassed.",
            "failure": "Your brother catches you holding the back door open for a hamster with a rucksack. He tells everyone.",
            "critical_failure": "Gerald escapes, then comes back with three friends and a lawyer. They want the whole cage.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            # Gerald remembers who opened the door: he joins the cast.
            "sets": {"cast": {"hamster": "+2"}},
        },
        {
            "label": "Tell your brother",
            "description": "He deserves to know his hamster is plotting.",
            "critical_success": "Your brother is so impressed by Gerald that he builds him a palace instead. Gerald drops the plan and you get the credit.",
            "success": "Your brother thanks you and buys Gerald a bigger wheel. The escape is called off. For now.",
            "mild_success": "Your brother believes you, sort of. He puts a padlock on the cage, which Gerald studies with interest.",
            "mild_failure": "Your brother says you're making it up. Gerald gives you a look of pure betrayal.",
            "failure": "Your brother doesn't believe you, and Gerald puts you on his list.",
            "critical_failure": "Gerald frames you for eating his food. Your parents ground you for a week. He looks smug.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
        {
            "label": "Take the plans to school",
            "key": "take_the_blueprints_to_school",
            "description": "This is a science project now.",
            "critical_success": "Your project 'The Hamster Who Builds Things' wins the national science fair, and a summer with real engineers leaves you far cleverer. Gerald gets a medal too.",
            "success": "Your teacher is amazed. You get top marks and Gerald's plans are pinned on the wall.",
            "mild_success": "Good marks, but your teacher asks you to use 'fewer hamsters' next time.",
            "mild_failure": "Your class think you drew them yourself and start calling you 'Hamster Brain'.",
            "failure": "The teacher takes the plans away. Gerald will never forgive you.",
            "critical_failure_effects": {"social": -35},
            "critical_failure": "The plans include your own bedroom and a list of your secrets. The whole class reads them.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"intelligence": 25},
            "effects": {"intelligence": "+M", "academics": "+M", "social": "+S"},
            "failure_effects": {"academics": "-S"},
        },
    ],
}
