# The Ghost Train Scarer

EVENT = {
    "id": "job_haunted_house_scarer",
    "stages": ["teen", "young_adult"],
    "title": "The Ghost Train Scarer",
    "description": (
        "The travelling funfair has hired you to jump out at people on the ghost train. "
        "You have a sheet with eye holes, a torch and a cupboard to hide in. Your "
        "manager, a tired man called Stan, says the real ghost who works here 'mostly keeps to himself'.\n\n"
        "The first carriage is coming. Something cold just tapped your shoulder."
    ),
    "options": [
        {
            "label": "Give it your best 'BOO'",
            "description": "Classic. Loud. From deep in your chest.",
            "critical_success": "Your 'BOO' is so magnificent the whole carriage screams and then applauds. Stan gives you a raise and a better sheet.",
            "success": "Screams echo through the tunnel. Riders come out shaking and buy tickets to go again. Stan is impressed.",
            "mild_success": "You get a good scream from one rider. The rest are eating candyfloss and don't look up.",
            "mild_failure": "Your voice cracks halfway through. It comes out as 'bwoop'. A child pats you on the head.",
            "failure": "You jump out too early, trip on your sheet and roll under the carriage. The riders think it's part of the ride. You don't.",
            "critical_failure": "You scare a pensioner so badly that she swings her handbag. It has a brick in it, for exactly this reason. You join the ghost train on a permanent contract.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "deadly": "Handbagged by a pensioner carrying a brick",
        },
        {
            "label": "Team up with the real ghost",
            "description": "He seems lonely. And very good at this.",
            "critical_success": "You and the ghost become the funfair's best act. He does the haunting and you do the talking. You tour the country together.",
            "success": "The ghost does the floating and you do the howling. Riders say it's the scariest thing they've ever seen.",
            "mild_success": "The ghost helps out, but keeps stopping to tell riders about his life in 1840. They find it scary, sort of.",
            "mild_failure": "The ghost is shy and won't come out. You spend your shift trying to coax him out of a wall.",
            "failure": "The ghost turns out to be scared of you. He quits and goes to haunt the dodgems.",
            "critical_failure": "The ghost possesses your sheet. It walks off by itself and gets a better job at a rival funfair.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "haunted",
                        ],
                    },
                    "success": "Your own ghost comes to work with you, and the two ghosts turn it into a competition. The riders have never screamed so much.",
                    "mild_success": "The two ghosts argue loudly about whose area it is, which is fairly frightening.",
                    "failure": "Your ghost and the funfair ghost fight over the tunnel. The ride is shut for a week.",
                },
            ],
        },
        {
            "label": "Hide in the cupboard and play on your phone",
            "description": "They'll scare themselves, surely.",
            "critical_success": "The riders scare each other badly in the dark, and you're paid for doing nothing. Best job ever.",
            "success": "You play games all shift. The ghost train's reviews somehow improve. Stan thinks you're a natural.",
            "mild_success": "A quiet shift, apart from the ghost reading over your shoulder and tutting.",
            "mild_failure": "Your phone screen lights up your face from below. Riders think you're terrifying, but Stan spots you slacking.",
            "failure": "The cupboard door locks. You're stuck in there until the funfair moves on to the next town.",
            "critical_failure": "The funfair moves on to the next town with you still in the cupboard. You wake up in Skegsby-on-Sea.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "money": "+XS"},
        },
    ],
}
