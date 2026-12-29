# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   services_postcard_from_pump_pump [galactic_services/shuttle_driver_calls.py]: take_a_takeaway_run_to_earth on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# Galactic Services: the food court.

EVENT = {
    "id": "services_food_court",
    "title": "The Food Court of Four Hundred Cuisines",
    "place": "galactic_services",
    "weight": 3,
    "description": (
        "The food court is the size of a football pitch, with four hundred counters and "
        "one very long queue. Every counter has a menu, and none of them has a price. "
        "A tannoy says 'YOUR ORDER IS READY' about once a minute, and nobody ever "
        "goes to collect it.\n\n"
        "Your stomach makes a noise. It's the only noise you understand."
    ),
    "options": [
        {
            "label": "Order the meal deal",
            "description": "Main, side, drink. All numbers, no pictures.",
            "critical_success": "Your meal deal is perfect: crispy, hot and a very bright blue. A chef comes out to see who ordered it. You're a regular, in an hour.",
            "success": "You get a meal that's warm, filling and slightly glowy. You finish it, and it's one of the best things you've eaten.",
            "mild_success": "The meal is fine. The drink is fizzy in a way you can feel in your teeth.",
            "mild_failure": "The side is a sort of sock. You can't tell if it's food or a sock. You eat it anyway.",
            "failure": "The main course is still alive, and takes offence. You leave hungry, with a bite mark.",
            "critical_failure": "The meal deal has a three-day aftertaste. Your thoughts are blue until Friday.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "You unwrap bread you baked yourself. Three chefs from three galaxies stop to ask for the recipe.",
                    "failure": "A seagull from another galaxy takes your own good loaf, then comes back to ask if there's more.",
                },
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "It's your own bread. Four queues turn to sniff it, and the moment is so like home that a tear is shed.",
                    "failure": "A seagull from another galaxy takes the lot, then comes back with friends to ask for the recipe.",
                },
            ],
            "label": "Eat your packed lunch",
            "description": "It was in your coat when you got left behind. It's a bit squashed.",
            "critical_success": "You open your packed lunch to find it's been warmed by the mall, and it's the best sandwich of your life. A passing tentacle gives you a thumbs up.",
            "success": "You eat your sandwich by the fountain. It tastes like home. A tear is shed.",
            "mild_success": "The sandwich is squashed but good. You feel a bit better, and a bit homesick.",
            "mild_failure": "Someone has eaten half your sandwich. You suspect the plant.",
            "failure": "A seagull from another galaxy swoops in and takes the rest. It's a lot bigger than a seagull.",
            "critical_failure": "You pick up the wrong lunch, which is for a different species. You're not sure what it is. You eat it anyway.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Join the longest queue",
            "description": "A long queue means it's good. That's a rule on every planet.",
            "critical_success": "The queue leads to a tiny stall run by a very old creature, who has been cooking one dish for six thousand years. It's the best thing you've ever eaten.",
            "success": "After two hours, you reach the front. It's noodles, and it's very good. The queue claps.",
            "mild_success": "After two hours, you reach the front. They've run out, but they give you a biscuit for your trouble.",
            "mild_failure": "After two hours, you reach the front. The counter is on a lunch break.",
            "failure": "You discover too late that the queue is for a bus. The bus leaves without you.",
            "critical_failure": "The queue is a very large family reunion. You're given a name badge, a seat and a lot of aunts.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_neptune_burger"}]},
                    "success": "The long queue is for Burger Kraken. They remember your order from Neptune. The queue claps.",
                    "failure": "You queue for two hours at the Kraken counter and get extra 'Sea Surprise' sauce, to go. You miss the bus carrying it.",
                }
            ],
        },
        {
            "label": "Try the mystery special",
            "description": "It's three letters and a symbol. The symbol is moving.",
            "difficulty": "hard",
            "critical_success": "The special is the finest dish in the known universe. You see colours, and you can speak Pigeon for an afternoon. You're not sure which is better.",
            "success": "The special is wonderful, and weird. You feel a bit taller and a bit more cheerful.",
            "mild_success": "The special is good, once you get past the first bite, which is a lot.",
            "mild_failure": "The special is hot, then cold, then not there. You eat the air.",
            "failure": "The special is very spicy, and your ears go out for an hour.",
            "critical_failure": "The special is a dare, and the staff are filming. You're the star of a very small, very loud video.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
        {
            "label": "Take a takeaway run to Earth",
            "description": "A counter needs a rider with a saucer licence. There's an order for your planet.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "You deliver the order hot, to your own next-door neighbour, who tips you enormously. You're home.",
            "success": "You deliver the order, park the saucer on autopilot back and walk to your own front door.",
            "mild_success": "The order arrives cold and the customer gives one star, but you're home.",
            "mild_failure": "You get the postcode wrong, circle Neptune for an hour and have to bring the food back.",
            "failure": "The counter checks your licence, squints at the photo and says it looks nothing like you.",
            "critical_failure": "You take the corner too fast and the soup goes everywhere. You spend the day cleaning the saucer.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["escaped_galactic_services"]},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}
