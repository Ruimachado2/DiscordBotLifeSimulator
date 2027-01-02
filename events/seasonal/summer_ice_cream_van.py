# The Ice-Cream Van

EVENT = {
    "id": "season_summer_ice_cream_van",
    "season": "summer",
    "weight": 2,
    "title": "The Ice-Cream Van",
    "description": (
        "A long, sticky summer afternoon. Then you hear it: the tinkling "
        "song of the ice-cream van, two streets away and getting further.\n\n"
        "The driver never stops on your road. They never have. Some say "
        "they never will. Today, that changes."
    ),
    "options": [
        {
            "label": "Chase the van on foot",
            "description": "Flip-flops on. Coins in fist. Go.",
            "critical_success": "You sprint so heroically that the driver stops out of pure respect, gives you a free double cone with two flakes and promises to stop on your road forever. A summer legend is born.",
            "success": "You catch the van at the corner, gasping, and get the biggest ice cream they sell. It tastes like victory.",
            "mild_success": "You catch it, but they've run out of everything except a single lemon lolly. Still, you earned that lolly.",
            "mild_failure": "Your flip-flop flies off and lands on the van's roof. The van drives away with it. You hop home.",
            "failure": "You chase it for three streets before realising it's a recycling lorry playing music. You lie on a lawn to recover.",
            "critical_failure": "You run straight through a garden sprinkler, a barbecue and a family photo shoot. The van is long gone. The photo, featuring you, mid-air, wins a competition.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "You've run ten kilometres for a medal; two streets for an ice cream is nothing. Victory tastes of chocolate flake.",
                    "critical_success": "You overtake the van. The driver has never seen anything like it and gives you free cones all summer.",
                    "failure": "You run it like a 10 kilometre race. It is a recycling lorry playing music, and you've run three very serious streets.",
                },
            ],
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Rally the street into an ambush",
            "description": "If the van won't come to us, we'll block the road.",
            "critical_success": "The whole street lines up with deckchairs across the road. The driver laughs, stops, and the afternoon turns into a surprise summer party. Everybody remembers who organised it.",
            "success": "Your neighbours join the cause and the van is surrounded by polite but determined people waving coins. Everyone gets a cone and a new friend.",
            "mild_success": "A few neighbours join in. The van stops, but only long enough to serve three of you. Morale is still high.",
            "mild_failure": "The ambush works, but on the wrong van. A very confused plumber is surrounded by people asking for sprinkles.",
            "failure": "The driver sees the crowd, panics and reverses all the way down the street. The neighbours blame you.",
            "critical_failure": "A local news crew films the 'ice-cream blockade' and calls it a riot. Your face, holding a wafer like a weapon, is the evening headline.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {
                "failure": {"neighbours": "-1"},
                "mild_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
            },
        },
        {
            "label": "Make your own ice cream",
            "description": "Who needs a van? You have a freezer and ambition.",
            "critical_success": "Your homemade raspberry ripple is so good the neighbours queue at your door. You open a little stall and earn some serious summer pocket money.",
            "success": "You make a batch of smooth, creamy ice cream from scratch. It's genuinely delicious and you're extremely smug.",
            "mild_success": "The ice cream tastes great but has the texture of gravel. You eat it with a fork.",
            "mild_failure": "Your 'ice cream' never quite freezes. You drink it through a straw and call it a milkshake.",
            "failure": "The mixture explodes in the blender and coats the kitchen ceiling. It drips on you for days.",
            "critical_failure": "You try a 'quick' freezing method from the internet involving salt, ice and a hairdryer. The kitchen floods and is now, technically, a salt marsh.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "critical_success_effects": {"money": "+L"},
        },
        {
            "label": "Let it go",
            "description": "Some dreams are meant to stay two streets away.",
            "critical_success": "You let the van go and find, at the very back of your freezer, a forgotten tub of fancy ice cream. What luck.",
            "success": "You sit in the shade with a glass of cold squash and accept your fate gracefully. It's a lovely afternoon anyway.",
            "mild_success": "You make peace with it, mostly, though you hum the van's tune for the rest of the day.",
            "mild_failure": "The tune gets stuck in your head. It stays there all evening. It's in your dreams.",
            "failure": "You hear the van every day now, always two streets away. You are starting to think it's personal.",
            "critical_failure": "The van finally parks right outside your house, just as you've given up, and plays its song at full volume until midnight. It never sells you anything.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
