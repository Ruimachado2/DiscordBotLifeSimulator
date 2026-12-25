# The Paddling Pool

EVENT = {
    "id": "season_summer_paddling_pool",
    "season": "summer",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Paddling Pool",
    "description": (
        "It is the hottest day of the year and you have bought a paddling pool. It is the size of a small car and it is still folded in the box. The instructions say 'inflate by mouth'.\n\n"
        "Next door's children are already watching over the fence with towels on their heads."
    ),
    "options": [
        {
            "label": "Inflate it by mouth",
            "description": "It is only air. How long can it take?",
            "critical_success": "You blow it up in one heroic breath, the children cheer and a neighbour hands over a lemonade. You feel about ten feet tall.",
            "success": "Forty minutes of puffing and the pool stands proud. You are dizzy and everyone is delighted.",
            "mild_success": "The pool is mostly inflated. One side sags like a tired jelly, but water goes in it.",
            "mild_failure": "You get it half-full of air and a lot of spit. You lie on the lawn and see stars.",
            "failure": "You blow until you are faint and the pool has a cheerful, leaking slump on one side.",
            "critical_failure": "You faint on the lawn. The children fan you with a sunhat and one of them takes a photo.",
            "checks": {"health": 1, "fitness": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Borrow the neighbour's foot pump",
            "description": "It is the sensible thing to do.",
            "critical_success": "The neighbour pumps it up in two minutes, then stays for the afternoon and brings a flask of squash and a deckchair.",
            "success": "The pool is up in no time, and the neighbour is delighted to be asked.",
            "mild_success": "The pump works, but you owe the neighbour an hour of chat about his shed.",
            "mild_failure": "The pump is the wrong sort of nozzle. You hold it on with tape and hope.",
            "failure": "The pump squeaks like a goose and wakes the baby two doors down.",
            "critical_failure": "The pump punctures the pool. Neighbours look on in silence while it exhales across the lawn.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
        },
        {
            "label": "Fill it with the garden hose",
            "description": "The water is a lovely, shocking cold.",
            "critical_success": "The pool fills, warms in the sun and becomes the best spot on the street. You get an invite to three barbecues.",
            "success": "A bracing, shrieking, perfect afternoon. Everyone gets very wet and nobody minds.",
            "mild_success": "The water is freezing, but you sit in it with a magazine and call that a holiday.",
            "mild_failure": "The hose slips and floods next door's border. You apologise with a bag of strawberries.",
            "failure": "The grass underneath is lumpy, and you sit on a daisy for forty minutes.",
            "critical_failure": "The hose bursts and the pool collapses. The whole garden is now a pond and the ducks arrive by teatime.",
            "checks": {"happiness": 1, "stress": -1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"happiness": "+M", "health": "+XS"},
        },
        {
            "label": "Take it back to the shop",
            "description": "Nobody ever drowned in a receipt.",
            "critical_success": "The shop gives you a refund, a fan and a free ice lolly for the walk home.",
            "success": "Refund, no questions. You go to the park instead and sit in the shade.",
            "mild_success": "You get a credit note, which is nearly the same thing.",
            "mild_failure": "It is not in its original packaging, so you get a smile and a leaflet.",
            "failure": "They tell you it is a seasonal item, and the season is over for them.",
            "critical_failure": "You queue for an hour, then discover you have brought the wrong box. It is a garden gnome.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "stress": "-XS"},
        },
    ],
}
