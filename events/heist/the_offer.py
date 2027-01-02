# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   heist_the_crew [heist/the_crew.py]: demand_a_bigger_cut on a win (next day); sign_up (next day)
# --- End of story links ---

# The Heist, part one: Gary pitches stealing the Golden Marrow. Signing up
# leads to heist_the_crew the next day.

EVENT = {
    "id": "heist_the_offer",
    "title": "Gary Has a Plan",
    "description": (
        "Gary Pocklington, who you last saw being sick on a school trip years ago, slides into "
        "the seat opposite you in the café. He's wearing sunglasses indoors. He orders a "
        "babyccino.\n\n"
        "'The Golden Marrow,' he whispers. 'Village show trophy. Solid gold, or at least "
        "very shiny. Saturday night it sits in the marquee with one pensioner guarding it. "
        "I need a crew. I need you.'"
    ),
    "stages": ["young_adult", "adult"],
    # Committee members are above this sort of thing (events/paths/).
    "conditions": {"flags": ["-path_committee"]},
    "once": True,
    "weight": 1,
    "options": [
        {
            "label": "Sign up",
            "description": "You've always wanted to wear a black polo neck. Now you have a reason.",
            "critical_success": "You shake hands so smoothly that Gary gets tears in his eyes. 'I knew it,' he says. You're in, and you're the brains.",
            "success": "You're in. Gary gives you a code name, 'The Badger'. You pretend not to love it.",
            "mild_success": "You're in, though Gary's code name for you is 'Steve'. You'll take it.",
            "mild_failure": "You say yes far too loudly. The whole café now knows about 'the marrow job'. Gary sighs, but you're still in.",
            "failure": "You sign up by shouting 'LET'S ROB THE MARROW' and high-fiving the waitress. You're in, and the village is watching.",
            "critical_failure": "You agree, then tell your mum, your neighbour and the parish newsletter. You're in. Everyone knows.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["heist_crew"]},
            "failure_sets": {"flags": ["heist_crew", "heist_suspected"]},
        },
        {
            "label": "Demand a bigger cut",
            "conduct": "selfish",
            "description": "If you're stealing a vegetable, you want most of the vegetable.",
            "critical_success": "Gary agrees to seventy-thirty in your favour, then thanks you for it. You're in, and you're the boss.",
            "success": "After a tense stare-off over the babyccino, Gary gives you the bigger cut. You're in.",
            "mild_success": "Gary grumbles, but agrees to the bigger cut. You're in.",
            "mild_failure": "Gary says he'll 'find someone less greedy' and leaves. The heist goes on without you.",
            "failure": "Gary is so offended he takes his babyccino and goes. You're out.",
            "critical_failure": "Gary storms off and leaves you to pay the bill. Seven babyccinos. He had been drinking a lot of them.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": -15},
            "critical_failure_effects": {"money": "-S"},
            "sets": {"flags": ["heist_crew", "heist_big_cut"]},
        },
        {
            "label": "Politely say no",
            "description": "You have a perfectly good life and no polo necks.",
            "critical_success": "Gary takes it so well he pays for your tea. You walk home feeling wonderfully law-abiding.",
            "success": "Gary shrugs and leaves. You enjoy the rest of your toast in peace.",
            "mild_success": "Gary sulks a bit, but leaves you alone. Mostly.",
            "mild_failure": "Gary keeps texting you 'last chance' with a marrow emoji. For hours.",
            "failure": "Gary refuses to accept no and follows you home, pitching. You finally lose him at the bus stop.",
            "critical_failure": "Gary sobs into his babyccino until the whole café glares at you. You leave in disgrace.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tip off the police",
            "description": "There might be a reward. There might be a sticker.",
            "critical_success": "The police foil the plan, give you a reward and a sticker, and the village show names a cucumber after you.",
            "success": "The sergeant thanks you and gives you a small reward from the show committee. The police send Gary away.",
            "mild_success": "The police say they'll 'keep an eye out'. You get a sticker and a few coins for helping.",
            "mild_failure": "The desk sergeant laughs for a solid minute. Gary hears you went to the police and glares at you in the street.",
            "failure": "The police don't believe a word, and Gary tells everyone you told on him. People in the village turn cold with you.",
            "critical_failure": "The police think YOU are planning it and take your fingerprints. Gary sends a card saying 'unlucky'.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
