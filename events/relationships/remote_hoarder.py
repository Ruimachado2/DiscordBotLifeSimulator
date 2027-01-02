# The Missing Remote

EVENT = {
    "id": "rel_remote_hoarder",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Missing Remote",
    "description": (
        "The television remote has vanished. Again. It is the fourth time "
        "this month and you are certain {partner} is hiding it.\n\n"
        "{partner} insists they have never touched it. Their cardigan "
        "pocket has an unmistakable rectangular bulge."
    ),
    "options": [
        {
            "label": "Search the cardigan",
            "description": "A swift, practised pat-down.",
            "critical_success": "You find the remote, three spare batteries and a mint from 1998. {partner} laughs until they cry and hands you the remote with a bow.",
            "success": "The remote is in the pocket. {partner} admits they like having control of something in the house.",
            "mild_success": "You find the remote, but {partner} snatches it back and says you can have it after the news.",
            "mild_failure": "You find a sandwich in the pocket, which is quite a different shape. {partner} eats it with great dignity.",
            "failure": "{partner} catches your hand mid-pat and has a long speech about personal space and cardigans.",
            "critical_failure": "The bulge was {partner}'s phone, and your pat triggers a very loud voice assistant. It orders a case of soup.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Buy a second remote",
            "description": "Fight fire with fire.",
            "critical_success": "The two remotes cancel each other out so neatly that you both give up and read books together. It is quite a nice evening.",
            "success": "Now you each have a remote and an uneasy peace. Neither of you has ever been so well armed.",
            "mild_success": "The new remote works on the telly but also, strangely, on the neighbour's garage. Still, peace.",
            "mild_failure": "The new remote controls only the volume. You turn it up in protest and {partner} turns it down.",
            "failure": "{partner} has cleverly hidden both remotes. You find them in the bread bin a week later.",
            "critical_failure": "The new remote is for a different television. It switches on the boiler, the fan and a distant garden light, and {partner} says it is your fault.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "money_lost": {
                "critical_failure": "-S",
                "failure": "-S",
                "mild_failure": "-S",
                "mild_success": "-S",
                "success": "-S",
                "critical_success": "-S",
            },
        },
        {
            "label": "Walk up and change the channel by hand",
            "description": "Like in the old days, in 1982.",
            "critical_success": "You and {partner} spend the evening taking turns to walk to the telly and back. It becomes a game and the fitness is a bonus.",
            "success": "{partner} is so impressed by your commitment that they give back the remote on the spot. You feel oddly powerful.",
            "mild_success": "You flick through all five channels. {partner} says nothing, but the remote soon turns up on the sofa.",
            "mild_failure": "The button on the front is stuck on a shopping channel. You and {partner} watch a man sell cutlery for two hours.",
            "failure": "You press the wrong button and lose every saved channel. {partner} stares at the screen in silence.",
            "critical_failure": "You hit the factory reset button and the telly now only speaks Portuguese. {partner} blames you for the rest of the month.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+XS", "happiness": "+S"},
        },
        {
            "label": "Declare a remote-free evening",
            "description": "Cards, tea and conversation.",
            "critical_success": "You and {partner} talk until midnight and rediscover each other. The remote is found next morning inside a slipper, and nobody minds.",
            "success": "An evening of cards and tea is surprisingly pleasant. {partner} wins every hand and gloats beautifully.",
            "mild_success": "It is quieter than expected, and you only check the empty sofa for the remote twice.",
            "mild_failure": "The cards go missing too. {partner} says that is not suspicious.",
            "failure": "The silence is awkward and a game of snap turns surprisingly nasty.",
            "critical_failure": "The cards, tea and conversation end with a row about who ate the last biscuit in 2019. Both of you retire to separate rooms with a book.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "rel_spoiled_episode", "within_days": 20}]
                    },
                    "success": "An evening of cards and tea. Nobody mentions the finale watched on the bus until the very last hand, and you both laugh.",
                    "failure": "Without the telly, the finale {partner} watched on the bus comes up again. It takes all evening to put it down.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
    ],
}
