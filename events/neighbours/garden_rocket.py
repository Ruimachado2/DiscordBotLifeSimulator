# Countdown Next Door

EVENT = {
    "id": "neighbour_garden_rocket",
    "weight": 0.5,
    "title": "Countdown Next Door",
    "description": (
        "For months your neighbour Dolores has been building something huge "
        "under a tarpaulin in her back garden. Today she pulls the cover off: "
        "it's a forty-metre rocket made of bin lids and old washing machines.\n\n"
        "She knocks on your door. \"Launch is at teatime. I need a co-pilot. "
        "Bring snacks.\""
    ),
    "options": [
        {
            "label": "Become co-pilot",
            "description": "One small step for your street.",
            "success": "The rocket actually works. You orbit the town twice, wave at your old school and land gently in the park. Dolores lets you keep the helmet.",
            "failure": "The rocket gets about two metres up, spins like a washing machine on full cycle and drops you both into Dolores's greenhouse. Everyone is fine. The tomatoes are not.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "stress": "+M"},
            "failure_effects": {"health": "-XXL"},
            "deadly": "Launched into orbit in a rocket made of bin lids. Technically still up there"
        },
        {
            "label": "Run mission control",
            "description": "Headset on. Lots of serious nodding.",
            "success": "You count down perfectly from your kitchen table. The launch is flawless and you get to say \"We have liftoff\" into a hairbrush.",
            "failure": "You say \"three, two, one\" too early and launch the rocket with Dolores still putting her shoes on. It is last seen heading for the coast.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"}
        },
        {
            "label": "Sell tickets to the launch",
            "description": "Deckchairs, hot dogs, souvenir mugs.",
            "success": "The whole town turns up. You sell out of hot dogs, deckchairs and mugs. Dolores is delighted with her share.",
            "failure": "The launch is delayed by four hours due to 'a squirrel in the engine'. You spend the evening issuing refunds to an angry crowd in the rain.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "social": "+M"}
        },
        {
            "label": "Report it to the council",
            "description": "There must be a form for this.",
            "success": "A council inspector arrives, examines the rocket and is so impressed he signs up as a passenger. You get a thank-you letter.",
            "failure": "The council fines YOU, because Dolores registered the rocket at your address. You are now legally the owner of a space programme.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "money": "+XS"}
        }
    ]
}
