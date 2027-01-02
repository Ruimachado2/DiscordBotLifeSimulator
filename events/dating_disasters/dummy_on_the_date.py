# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_dummy_on_the_date [dating_disasters/after_date_dummy_on_the_date.py]: order_a_pudding_for_mr_biscuit on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Dummy on the Date

EVENT = {
    "id": "date_dummy_on_the_date",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "Table for Three",
    "description": (
        "Your date arrives at the bistro with a ventriloquist's dummy "
        "called Mr Biscuit, in a tiny blazer. 'Hope you don't mind,' they "
        "say, without moving their lips. 'He gets lonely.'\n\n"
        "Mr Biscuit looks at you with painted eyes. He has already ordered "
        "the wine."
    ),
    "options": [
        {
            "label": "Talk to Mr Biscuit directly",
            "description": "He seems to be in charge.",
            "critical_success": "Mr Biscuit adores you. By dessert, he is giving you relationship advice, and your date, laughing and beaming, has never looked so charming.",
            "success": "You and Mr Biscuit get on really well. Your date seems pleased and a little jealous.",
            "mild_success": "Mr Biscuit is a good conversationalist but a terrible listener. The date is fun in a strange way.",
            "mild_failure": "Mr Biscuit says something rude about your jumper, and your date apologises on his behalf in the same voice.",
            "failure": "Mr Biscuit and your date start arguing, and you become the referee in a quarrel between one person.",
            "critical_failure": "Mr Biscuit proposes. Your date tries to take the proposal back. Nobody can tell who is who now.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "date_borrowed_dog"}]},
                    "critical_success": "You tell Mr Biscuit about the other Biscuit, the spaniel. He is so moved that he lets your date have a turn talking.",
                    "success": "'I once borrowed a Biscuit,' you say. Mr Biscuit wants the whole story, and your date seems pleased.",
                    "failure": "You call him a good boy, out of habit from the last Biscuit. Your date takes him to the cloakroom.",
                }
            ],
        },
        {
            "label": "Ignore the dummy",
            "description": "Talk to the human. Firmly.",
            "critical_success": "You speak only to your date, and they love it. Mr Biscuit slumps, defeated, and a real date begins at last.",
            "success": "Your date warms to you, and Mr Biscuit sits quietly in the corner. It's the most normal date you've had in months.",
            "mild_success": "The date goes on, with Mr Biscuit glaring from his chair. You feel watched.",
            "mild_failure": "Mr Biscuit coughs loudly every time you speak. It is hard to ignore a cough from wood.",
            "failure": "Your date says you are 'hurting Biscuit's feelings' and leaves to comfort him in the cloakroom.",
            "critical_failure": "Mr Biscuit falls off his chair and is taken, with some drama, to the kitchen by a waiter. Your date follows. They don't come back.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "+S", "happiness": "-XS"},
        },
        {
            "label": "Bring your own puppet",
            "description": "You have one in your bag, apparently.",
            "critical_success": "Your sock puppet and Mr Biscuit have a huge argument. The restaurant applauds. You and your date leave arm in arm, snorting with laughter.",
            "success": "The puppets become best friends, and the date gets a lot more fun. You both give them voices all night.",
            "mild_success": "Your puppet is a bit smaller and cheaper than Mr Biscuit. Still, it holds its own.",
            "mild_failure": "Your puppet is a mitten. Mr Biscuit is visibly unimpressed.",
            "failure": "Your puppet gets stuck on your hand, and a waiter is called to help. Mr Biscuit enjoys it.",
            "critical_failure": "Your puppet knocks over the wine. Mr Biscuit is soaked. Your date cries loudly and forgives only the puppet.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS", "social": "+S"},
        },
        {
            "label": "Order a pudding for Mr Biscuit",
            "description": "Win over the real boss.",
            "critical_success": "Mr Biscuit, who cannot eat, is moved to tears by the thought. Your date is overcome and gives you a handwritten note with their number on it.",
            "success": "The pudding charms everyone. Your date says it's the sweetest thing anyone has done for Biscuit.",
            "mild_success": "Mr Biscuit gets the dessert and your date eats it for him. You split the bill, with some confusion over who owes what.",
            "mild_failure": "The waiter will not serve a dummy. You argue at length with him about it, and the pudding goes cold.",
            "failure": "The pudding is covered in custard and goes all over Mr Biscuit's blazer. Your date does not forgive you tonight.",
            "critical_failure": "The bill comes with three puddings charged, and a 'dry cleaning fee' for Mr Biscuit's blazer. They split it with you, 'for the boys'.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "-S", "happiness": "+S", "social": "+S"},
        },
    ],
}
