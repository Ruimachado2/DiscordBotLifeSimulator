# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_fitness_convert [friends/after_friend_fitness_convert.py]: come_to_the_finish_line_with_snacks on a loss (in 2 to 8 days)
#   after_friend_fitness_convert_well [friends/after_friend_fitness_convert_well.py]: come_to_the_finish_line_with_snacks on a win (in 2 to 8 days)
# --- End of story links ---

# The Fitness Convert

EVENT = {
    "id": "friend_fitness_convert",
    "stages": ["young_adult", "adult"],
    "title": "Your Friend Loves Running",
    "description": (
        "Your friend has discovered running. They talk about it before hello and after goodbye. They have a watch that tells them how they feel.\n\n"
        "They have signed you up for a 5K. You found out from the watch."
    ),
    "options": [
        {
            "label": "Train properly with them",
            "description": "Early mornings. Proper trainers. Joy, apparently.",
            "critical_success": "You enjoy it so much that your friend weeps. You finish near the front and a stranger gives you a banana.",
            "success": "You train well and cross the finish line upright. Your friend gives you a medal made of shortbread.",
            "mild_success": "You manage most of it. You walk the last kilometre, complaining a lot.",
            "mild_failure": "You keep stopping to look at things. You see six dogs and a field of sheep.",
            "failure": "You get a stitch in the first hundred metres and spend the race in a state of regret.",
            "critical_failure": "You run the wrong way round the course, win nothing and wave at the real winners as they pass you.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "critical_success": "You've run a 10K. A 5K is a warm-up. You lap your friend, then go back to cheer them in.",
                    "success": "You've done double this before. You stroll over the line and your friend's watch is deeply confused.",
                    "mild_success": "The 10K medal didn't mean you'd kept it up. You finish, very pink in the face.",
                    "failure": "You tell everyone you've run a 10K, set off much too fast and finish behind a man dressed as a teapot.",
                }
            ],
            "checks": {"fitness": 1, "health": 1},
            "failure_effects": {"health": "-S"},
            "effects": {"fitness": "+M", "happiness": "+S"},
        },
        {
            "label": "Pretend to be injured",
            "conduct": "shifty",
            "description": "A very convincing limp.",
            "critical_success": "Your limp is so good that you get a free seat on the bus and a round of applause from the queue.",
            "success": "Your friend feels terrible and brings you soup. You are not at all injured, and the soup is excellent.",
            "mild_success": "Your friend believes you, mostly, but starts a stretching routine for you at the sofa.",
            "mild_failure": "You limp on the wrong leg. Your friend notices at once and says nothing, which is worse.",
            "failure": "Your friend suggests a physio. A real one. Their cousin. It's booked for Tuesday.",
            "critical_failure": "You pretend so hard that you actually trip over the kerb. A real injury beats a fake one every time.",
            "checks": {"social": 1, "intelligence": 1},
            "failure_effects": {"health": -15, "social": "-S"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Come to the finish line with snacks",
            "description": "Support, but sitting down.",
            "critical_success": "Your snack stand becomes the heart of the race and the winner takes a flapjack on the podium. Your friend is thrilled.",
            "success": "Everyone loves the snacks. Your friend finishes with a smile and half a sausage roll in each hand.",
            "mild_success": "Snacks are enjoyed. Slightly too many were for you.",
            "mild_failure": "You get there late and the sausage rolls are warm and sad. Your friend has already finished.",
            "failure": "You eat all the snacks while waiting. Your friend arrives to an empty table and you smile, covered in crumbs.",
            "critical_failure": "You hand out snacks at a different race entirely. A very polite man wins the egg and spoon.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "-XS"},
        },
        {
            "label": "Tell them you're not a runner",
            "conduct": "honest",
            "description": "Honesty. Awkward, honest honesty.",
            "critical_success": "Your honesty is so refreshing that your friend admits they hate it too, and you both spend the morning in a cafe.",
            "success": "Your friend takes it well and swaps the 5K for a long lunch. A good result.",
            "mild_success": "Your friend nods bravely and sends you three motivational quotes anyway.",
            "mild_failure": "Your friend is hurt, in a small and watch-measured way, but gets over it.",
            "failure": "Your friend goes quiet and the watch reports a 'rough morning'. You feel responsible.",
            "critical_failure": "Your friend reads your honesty aloud in the group chat, with commentary.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "You invite them to the gym instead, where Big Winston hugs them until they forget about the 5K.",
                    "mild_failure": "Your friend points out your gym card. You have no good answer.",
                }
            ],
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "social": "+S"},
        },
    ],
}
