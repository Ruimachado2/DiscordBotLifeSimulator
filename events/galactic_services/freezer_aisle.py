# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   services_postcard_from_pump_pump [galactic_services/shuttle_driver_calls.py]: borrow_the_delivery_saucer on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# Galactic Services: the cold aisle. A character with the forever-warm
# pebble (forever_warm_pebble) gets an extra option.

EVENT = {
    "id": "services_freezer_aisle",
    "title": "The Freezer Aisle (Absolute Zero)",
    "place": "galactic_services",
    "weight": 2,
    "description": (
        "The corridor to the only shop that sells anything you can eat is a freezer "
        "aisle, and the freezer is set to absolute zero. A little sign says 'MIND YOUR "
        "BREATH'. Your breath is, in fact, a small, solid object that falls on the floor.\n\n"
        "On the far side, in a glowing cabinet, are the ready meals. They look hot. "
        "You can't be sure, from here."
    ),
    "options": [
        {
            "label": "Hold the forever-warm pebble",
            "description": "Glorp's gift. It's still warm, even here.",
            "conditions": {"flags": ["forever_warm_pebble"]},
            "difficulty": "easy",
            "critical_success": "The pebble glows, and a small, warm bubble forms round you. You stroll down the aisle like a king, and everyone cold stares as you walk by.",
            "success": "The pebble keeps you warm, and you cross the aisle in comfort. The ready meal is also warm, from the pebble.",
            "mild_success": "The pebble helps, though your nose and ears are very cold. You get there, and back.",
            "mild_failure": "The pebble is warm, but your fingers are not. You drop the meal, on the way back.",
            "failure": "The pebble is warm, but the aisle is bigger than you thought. You turn back, shivering, but alive.",
            "critical_failure": "The pebble is so warm that a nearby freezer starts to defrost. A very angry shopkeeper has a few words.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+S", "stress": "-S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Run across it",
            "description": "It's forty metres. It's cold. It's just forty metres.",
            "critical_success": "You run so fast that you generate your own warmth. You arrive in the ready meals aisle with a glow, and a very small steam cloud.",
            "success": "You sprint across, grab a meal and sprint back. Your fingers are numb, but you did it.",
            "mild_success": "You make it, but you're blue by the end. A kind passer-by lends you a scarf.",
            "mild_failure": "You make it halfway, and slide the rest of the way on your front. It's actually quite fast.",
            "failure": "You freeze, mid-stride, for ten minutes. A very polite staff member thaws you with a hairdryer.",
            "critical_failure": "You freeze solid in a lovely running pose and nobody thinks to defrost you. You're priced up and shelved between the peas and a moon pie.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "fitness": "+XS"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "deadly": "Frozen solid in aisle nine",
        },
        {
            "label": "Buy a thermal coat from the kiosk",
            "description": "It's a bit expensive. It's very orange. It's got a hood with ears.",
            "critical_success": "The coat is a masterpiece: warm, bright and the right size. The kiosk owner gives you a discount, and a free scarf. You never want to take it off.",
            "success": "The coat fits, and keeps you warm. You look a bit like a very large carrot. You don't care.",
            "mild_success": "The coat is a little short in the arms, but it's warm.",
            "mild_failure": "The coat is for someone with eight arms. You wear it, and get cold in four places.",
            "failure": "The coat is a sort of tent, with heating that works some of the time.",
            "critical_failure": "The coat is a cheap copy. It shrinks in the cold, and gets very, very tight. You pay to be cut out of it, and there's no refund.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "money_lost": {
                "mild_success": "-S",
                "success": "-S",
                "critical_success": "-S",
                "critical_failure": -110,
            },
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Skip the hot meal",
            "description": "Some things aren't worth it.",
            "critical_success": "You decide not to bother, and find a perfectly good biscuit in your pocket. It's the best biscuit.",
            "success": "You skip it, and have a snack from the vending machine. It's fine, and it's warm.",
            "mild_success": "You skip it, and are a bit hungry. It's just one meal.",
            "mild_failure": "You skip it, and spend the afternoon thinking about it. It's a long afternoon.",
            "failure": "You skip it, and your stomach makes a noise that carries across the mall.",
            "critical_failure": "You skip it, and smell a fantastic dinner from the staff room. It's a very, very long evening.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_lost": {"success": "-XS"},
        },
        {
            "label": "Borrow the delivery saucer",
            "description": "It's parked by the frozen peas with the keys in. You've got a licence.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "You fly the whole week's deliveries on the way, land in your own street and keep a tub of space ice cream as a tip.",
            "success": "You slide into the pilot's seat, mirror, signal, hyperspace, and you're home before the peas thaw.",
            "mild_success": "You get home, after a wrong turn at the Moon roundabout. The supermarket sends a polite note.",
            "mild_failure": "The saucer is in reverse. You back into a stack of trolleys, and the manager takes the keys.",
            "failure": "The saucer won't start without a staff lanyard. You sit in it going 'vroom' until you're asked to leave.",
            "critical_failure": "You pull the wrong lever and tip four tonnes of frozen peas into the aisle. You're not going anywhere today.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["escaped_galactic_services"]},
        },
    ],
}
