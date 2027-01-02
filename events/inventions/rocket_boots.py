# Rocket Boots

EVENT = {
    "id": "invent_rocket_boots",
    "title": "Rocket Boots",
    "description": (
        "You've glued two big fireworks and a bike bell to your best "
        "shoes. You call them Rocket Boots. Your mum calls them 'a "
        "conversation we're going to have later'.\n\n"
        "Your mates have gathered in the park to watch. Someone is "
        "already filming. Someone else is already calling an ambulance, "
        "just in case."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Light them both at once",
            "description": "Full power, straight up.",
            "critical_success": "You fly over the park, loop the church spire and land perfectly on the bandstand. You're a local legend forever.",
            "success": "You shoot up twenty feet, hover for a glorious second and land in a hedge. Your mates go wild.",
            "mild_success": "You go up about a metre and come down on your bum. It still counts as flying.",
            "mild_failure": "Only one boot goes off. You spin round in circles until you're sick.",
            "failure": "You fly sideways into the duck pond, then out the other side into a tree.",
            "critical_failure": "You go straight up, very fast, with no brakes, towards the church spire.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+L"},
            "failure_effects": {"health": -30},
            "sets": {"flags": ["mood_viral"]},
            "deadly": "Rocket boots, no brakes, one church spire",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "dare_leaf_blower_jetpack", "option": "full_throttle"}
                        ]
                    },
                    "success": "After the leaf blowers, this feels almost sensible. You shoot up, hover and pick your own hedge.",
                    "failure": "The leaf blowers should have taught you. Duck pond, then tree.",
                },
            ],
        },
        {
            "label": "Test them on a garden gnome first",
            "description": "Safety first. Gnome second.",
            "critical_success": "The gnome flies over three gardens and lands perfectly on next door's birdbath. It's gnome history. NASA probably watches the video.",
            "success": "The gnome takes off beautifully. You learn a lot. Your mates cheer.",
            "mild_success": "The gnome wobbles up and back down. You learn a little something.",
            "mild_failure": "The gnome won't take off. It just sits there, fizzing at you.",
            "failure": "The gnome goes through next door's greenhouse. It was next door's gnome.",
            "critical_failure": "The gnome flies off and is never found. Police later find it on the town hall roof.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "money_lost": {"failure": "-M"},
        },
        {
            "label": "Sell tickets to watch",
            "description": "If you're going to do something stupid, charge for it.",
            "critical_success": "Hundreds of people buy tickets. You make a fortune, then say you're 'saving the launch for next week'.",
            "success": "You sell tickets to forty people. The boots only make a small fizz, but the crowd still enjoyed the waiting.",
            "mild_success": "Six people pay, including your nan, twice.",
            "mild_failure": "The park keeper arrives and confiscates the boots and the takings.",
            "failure": "People want their money back when the boots don't go off. You give it back, plus extra.",
            "critical_failure": "The boots go off in the ticket tin. Your takings are scattered all over the park, on fire.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Take the fireworks off",
            "description": "Shoes are for walking.",
            "critical_success": "Your mum is so proud of your good sense that she buys you proper trainers and lets you stay up late.",
            "success": "You take them off safely. Your shoes are a bit burnt, but you still have all your toes.",
            "mild_success": "One firework comes off. The other is stuck. You walk with a slight hiss.",
            "mild_failure": "The glue won't come off. You have to wear them everywhere.",
            "failure": "One goes off while you're pulling it off, and burns your hand. And your fringe.",
            "critical_failure": "They go off just as you take them off, and the shoes fly into the sky without you. You're barefoot, and in a lot of trouble.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
