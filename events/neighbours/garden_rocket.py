# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_second_rocket [neighbours/second_rocket.py]: run_mission_control on a win (in 10 to 25 days)
# --- End of story links ---

# Countdown Next Door

EVENT = {
    "id": "neighbour_garden_rocket",
    "weight": 0.5,
    "title": "Countdown Next Door",
    "description": (
        'For months your neighbour Dolores has been building something huge under a big plastic sheet in her back garden. Today she pulls the sheet off: it\'s a forty-metre rocket made of bin lids and old washing machines.\n\nShe knocks on your door. "Launch is at teatime. I need a co-pilot. Bring snacks."'
    ),
    "options": [
        {
            "label": "Become co-pilot",
            "text_variants": [
                {
                    "conditions": {"experiences": ["saucer_pilot"]},
                    "success": "You've flown a saucer, so bin lids don't scare you. You go twice round the Earth over your town and land gently in the park.",
                    "failure": "You reach for controls that a saucer would have. The rocket only has a handle for wringing washing. It spins like a washing machine and drops.",
                }
            ],
            "description": "One small step for your street.",
            "critical_success": "The rocket reaches the Moon. You plant a bin lid with your street's name on it, eat the snacks in zero gravity and are home in time for tea.",
            "success": "The rocket actually works. You orbit the town twice, wave at the school and land gently in the park. Dolores lets you keep the helmet.",
            "mild_success": "You make it into space, but the snacks float off and so does the steering wheel. You land in a farmer's field, bruised but thrilled.",
            "mild_failure": "The rocket rises a few metres, puffs out smoke and comes down in the next garden. You climb out with a twisted ankle, burnt eyebrows and a story.",
            "failure": "The rocket gets about two metres up, spins like a washing machine on full cycle and drops you both into Dolores's greenhouse. Everyone is fine. The tomatoes are not.",
            "critical_failure": "The rocket spins into the sky, circles the church tower and drops into the river. A rowing club fishes you out, frozen and covered in bandages.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "stress": "+M"},
            "failure_effects": {"health": "-XXL"},
            "deadly": "Launched into orbit in a rocket made of bin lids. Technically still up there",
        },
        {
            "label": "Direct it from the ground",
            "key": "run_mission_control",
            "description": "Headset on. Lots of serious nodding.",
            "critical_success": "Your countdown is so exact that a space agency rings to ask for your notes. Dolores calls on the radio from space to say you're the best helper on the street.",
            "success": 'You count down perfectly from your kitchen table. The launch is flawless and you get to say "We have liftoff" into a hairbrush.',
            "mild_success": "The launch goes well, but you lose radio contact for an hour and spend it shouting into a hairbrush. Dolores lands safely in a car park.",
            "mild_failure": "You accidentally count down in French. The rocket launches late and Dolores has to land it while reading the manual.",
            "failure": 'You say "three, two, one" too early and launch the rocket with Dolores still putting her shoes on. It is last seen heading for the coast.',
            "critical_failure": "You press the wrong button and launch your own kitchen table. It lands in the town square. The rocket stays exactly where it was.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sell tickets to the launch",
            "description": "Deckchairs, hot dogs, souvenir mugs.",
            "critical_success": "The launch draws thousands and a TV crew. You sell every ticket, every hot dog and the film rights. Dolores buys a second rocket.",
            "success": "The whole town turns up. You sell out of hot dogs, deckchairs and mugs. Dolores is delighted with her share.",
            "mild_success": "A decent crowd turns up, but half of them watch from the next street for free. You still sell enough hot dogs to make a little.",
            "mild_failure": "Only nine people come, and six of them are Dolores's relatives expecting free entry. You eat most of the hot dogs yourself.",
            "failure": "The launch is delayed by four hours due to 'a squirrel in the engine'. You spend the evening issuing refunds to an angry crowd in the rain.",
            "critical_failure": "The rocket launches early and the blast blows away your stall, your deckchairs and your cash box. The hot dogs land in the next county.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "social": "+M"},
        },
        {
            "label": "Report it to the council",
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "As a councillor you report it to yourself, hold a short meeting and sign yourself up as a passenger. You get a thank-you badge.",
                    "failure": "The council finds that a councillor has a rocket registered at their address. It is you. There's an inquiry and a fine.",
                }
            ],
            "description": "There must be a form for this.",
            "critical_success": "The council lets Dolores launch and names you the town's official Space Safety Officer, with a bright yellow jacket and a small fee.",
            "success": "A council inspector arrives, examines the rocket and is so impressed he signs up as a passenger. You get a thank-you letter.",
            "mild_success": "The council approves the launch on condition you stand next to it holding a fire extinguisher. You do. It's quite relaxing.",
            "mild_failure": "The council sends a form. Then another form. You fill in forty pages, and by the time it's approved the rocket has already gone.",
            "failure": "The council fines YOU, because Dolores registered the rocket at your address. You are now legally the owner of a space programme.",
            "critical_failure": "The council declares your house the official launch site and orders you to evacuate it. You watch the countdown from a camping chair in the rain.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "money": "+XS"},
            "standing": {
                "failure": {"council": "-1"},
                "success": {"council": "+1"},
                "critical_success": {"council": "+2"},
            },
        },
        {
            "label": "Give her some flying tips",
            "description": "You've actually flown something. Admittedly a saucer.",
            "critical_success": "She moves the washing drums, adds a rudder and the thing flies like a dream. The Moon suddenly looks possible.",
            "success": "She takes notes on the back of a bin lid and the launch is smooth.",
            "mild_success": "She takes half the advice. It flies, in a half-advised sort of way.",
            "mild_failure": "Saucer advice does not work for bin lids. It goes sideways into the washing line.",
            "failure": "She says a saucer is cheating, and takes it personally.",
            "critical_failure": "You demonstrate with the big lever. It was the launch lever.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
