# Miniature: crossing the kitchen for food.

EVENT = {
    "id": "miniature_kitchen_expedition",
    "title": "The Kitchen Expedition",
    "forms": ["miniature"],
    "description": "You're starving. There is a biscuit on the kitchen table, which is now roughly the height of a cathedral.",
    "options": [
        {
            "label": "Climb the tablecloth",
            "description": "Hand over hand.",
            "critical_success": "You scale it like a mountaineer and feast on a biscuit bigger than your bed, with enough left for a month.",
            "success": "A long climb, but the biscuit is magnificent.",
            "mild_success": "You reach the top and manage a few crumbs.",
            "mild_failure": "You get halfway, slide down and settle for a crumb off the floor.",
            "failure": "The cloth slips. You, the sugar bowl and the biscuit all come down together.",
            "critical_failure": "You fall into the butter dish as the sun comes through the window. It melts. You sink slowly, golden and very small.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -20},
            "deadly": "Drowned in the butter dish",
        },
        {
            "label": "Build a catapult",
            "description": "A spoon, a cork and ambition.",
            "critical_success": "Your catapult brings down the whole biscuit tin. It's the finest piece of engineering this kitchen has ever seen.",
            "success": "One shot, one biscuit. You're a genius.",
            "mild_success": "You chip off a decent corner.",
            "mild_failure": "The elastic band snaps and stings.",
            "failure": "You launch yourself instead and land in the sink.",
            "critical_failure": "You knock a mug off the table. It misses you by the width of a crumb and you don't sleep.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Shout for help",
            "description": "Someone might be listening.",
            "critical_success": "Someone hears you, and serves you a banquet in a doll's tea set. You are treated like royalty.",
            "success": "Eventually somebody hears a squeak and lowers a biscuit.",
            "mild_success": "You shout yourself hoarse and get a raisin.",
            "mild_failure": "Nobody hears you. You eat something from under the fridge.",
            "failure": "Somebody hears squeaking and puts down a mousetrap.",
            "critical_failure": "Somebody hoovers the kitchen. You spend the day in the bag.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Ride Gerald up the curtain",
            "description": "He knows every route in the house.",
            "critical_failure": "Gerald stops halfway to wash his face, and you don't hold on.",
            "failure": "He takes the wrong curtain and you both come down in the sink.",
            "mild_failure": "Gerald eats the biscuit before you've dismounted.",
            "mild_success": "A bumpy ride, and he takes the bigger half.",
            "success": "Gerald gets you there in seconds and you split the biscuit.",
            "critical_success": "He shows you his secret store behind the bread bin. You feast like royalty.",
            "conditions": {
                "cast": {
                    "hamster": {
                        "min": 1,
                    },
                },
            },
            "difficulty": "easy",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "health": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Bounce up to the table",
            "description": "Falling off things has stopped mattering.",
            "critical_failure": "You bounce out of the window and spend all day bouncing back.",
            "failure": "You bounce all round the kitchen and never once hit the table.",
            "mild_failure": "You keep bouncing just short of the edge.",
            "mild_success": "Twenty bounces and you snatch a few crumbs on the way past.",
            "success": "One great boing and you're on the biscuit. Getting down is the fun part.",
            "critical_success": "You bounce off a saucer, the kettle and the ceiling, and land holding the whole packet.",
            "conditions": {
                "flags": ["mut_rubber_bones"],
            },
            "difficulty": "easy",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Climb it three-handed",
            "description": "Two to climb and one for the biscuit.",
            "critical_failure": "All three hands let go at once, each thinking another had it.",
            "failure": "Your hands get in a knot and you slide into the sugar.",
            "mild_failure": "You reach the top and drop the biscuit off the far side.",
            "mild_success": "Up you go, and come back with what one hand can carry.",
            "success": "You climb quickly up the cloth and bring the biscuit down in style.",
            "critical_success": "You're up and down three times before lunch and stock a whole larder.",
            "conditions": {
                "flags": ["mut_third_arm"],
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+M",
            },
            "failure_effects": {
                "health": -15,
            },
        },
    ],
}
