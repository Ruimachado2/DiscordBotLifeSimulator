# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_glorp_returns [alien_abduction/glorp_returns.py]: show_glorp_around_school on a win (in 14 days)
# --- End of story links ---

# The Exchange Student From Very Far Away

EVENT = {
    "id": "alien_exchange_student",
    "stages": ["teen"],
    "weight": 0.5,
    "title": "The Exchange Student From Very Far Away",
    "description": "Your school has a new exchange student, and your family has been chosen to have them stay. Their name is Glorp. They're seven foot tall, a bit see-through, and 'from Belgium'.\n\nGlorp has just eaten the TV remote and is asking what 'homework' is for.",
    "options": [
        {
            "label": "Show Glorp around school",
            "description": "Be a good host.",
            "critical_success": "Glorp is the most popular student in history. They win the talent show by lifting the headteacher into the air with their mind, you're their best friend, and they give you a strange little device to press when you're older.",
            "success": "Glorp loves school. Everyone wants to sit with you two at lunch. At the end of term, Glorp gives you a strange little device and says, 'Press it when you're older.'",
            "mild_success": "Glorp enjoys school but eats the class hamster. It's fine, it comes out again, a bit puzzled. At the end of term, Glorp gives you a strange little device and says, 'Press it when you're older.'",
            "mild_failure": "Glorp tries PE and accidentally throws the netball into orbit. You get blamed.",
            "failure": 'Glorp tells everyone you\'re its "specimen". It means it kindly. Nobody takes it kindly.',
            "critical_failure": "Glorp takes over the school assembly and announces the invasion is next Tuesday. They were joking. You think.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Glorp"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "Glorp is the most popular student in history. They win the talent show by lifting the headteacher into the air with their mind, and say the win is for you, their guide. They also give you a strange little device to press when you're older.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "followup": {"event": "alien_glorp_returns", "in_days": 14},
        },
        {
            "label": "Help with their homework",
            "conduct": "kind",
            "description": "Glorp is struggling with long division.",
            "critical_success": "Glorp explains maths from a world with eleven directions. You both get top marks and you now understand the universe a bit.",
            "success": "You teach Glorp long division and Glorp teaches you a much faster method. You both win.",
            "mild_success": "Glorp's homework is great but written in glowing green symbols. Half marks.",
            "mild_failure": "You help, but Glorp helps more, and now your homework is also in glowing green symbols.",
            "failure": "Glorp eats both sets of homework. The teacher does not believe you.",
            "critical_failure": "Glorp solves a maths problem that has never been solved. The government wants a word, with you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "academics": "+M"},
            "failure_effects": {"academics": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "time_teenage_grandad"}]},
                    "success": "You teach Glorp long division and Glorp teaches you a much faster method. It beats anything you picked up from your teenage grandad.",
                    "failure": "Glorp eats both sets of homework. The teacher, who still remembers the boy in flares, asks what it is about your family.",
                }
            ],
        },
        {
            "label": "Ask where they're really from",
            "description": "Belgium, they said. With antennae.",
            "critical_success": "Glorp admits everything and shows you their home planet through the bathroom mirror. It's beautiful. You're sworn to secrecy.",
            "success": "Glorp tells you the truth and you keep their secret. You've never had a better friend.",
            "mild_success": "Glorp says 'near Belgium' and won't say any more. It's a start.",
            "mild_failure": "Glorp panics and wipes your memory a little. You've forgotten your PIN number.",
            "failure": "Glorp's parents arrive to collect them, in a saucer, in the middle of PE.",
            "critical_failure": "Glorp tells you, then tells you that now they have to take you home with them. The saucer stops for fuel halfway, at a service station the size of a small moon. Glorp's parents go in for 'one quick coffee' and don't come out. You're left with a packed lunch.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "critical_failure_sets": {"place": "galactic_services"},
        },
        {
            "label": "Keep out of Glorp's way",
            "description": "Hide in your room until the exchange is over.",
            "critical_success": "Glorp understands you want to be alone and leaves you a goodbye present: a small stone that's always warm.",
            "success": "Glorp keeps to themselves. The house is quiet, apart from the humming.",
            "mild_success": "Glorp keeps out of your way, but you can hear them eating the furniture.",
            "mild_failure": "Glorp thinks you're shy and keeps sliding notes under your door. Glowing notes.",
            "failure": 'Glorp moves into your room to "help you be less shy". Glorp snores.',
            "critical_failure": "Glorp adopts you as their pet. Your parents seem fine with it.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "critical_success_sets": {"flags": ["forever_warm_pebble"]},
        },
    ],
}
