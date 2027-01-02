# Your Teenager Hates You

EVENT = {
    "id": "rel_kid_teenager",
    "stages": ["adult"],
    "min_age": 38,
    "max_age": 58,
    # Not while the baby is still a baby (about 7 days a year at this age).
    "conditions": {
        "children": {"min": 1},
        "not_happened": [
            {
                "event": "rel_baby_question",
                "option": "let_s_have_a_baby",
                "outcome": "win",
                "within_days": 84,
            },
            {"event": "rel_surprise_twins", "within_days": 84},
            {"event": "rel_little_blue_line", "within_days": 84},
            {
                "event": "rel_box_room",
                "option": "start_painting",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_baby_shoes",
                "option": "say_yes_to_the_shoes",
                "outcome": "win",
                "within_days": 84,
            },
        ],
    },
    "title": "Your Teenager Hates You",
    "description": (
        "{child} has turned into a teenager overnight. They communicate "
        "only in sighs. They have dyed their hair the colour of a "
        "highlighter.\n\n"
        "Today they told you that you are 'literally so embarrassing' "
        "because of the way you breathe."
    ),
    "options": [
        {
            "label": "Become the cool parent",
            "description": "Learn the slang. Get a skateboard.",
            "critical_success": "Your kickflip goes viral, {child}'s friends ask for lessons, and {child} admits, quietly and only once, that you're 'not that bad'.",
            "success": "Against all odds, your skateboard trick goes viral at their school. You are briefly, impossibly cool.",
            "mild_success": "You land one trick, then fall into a hedge. {child} films it. It's popular, and you're not sure in which way.",
            "mild_failure": "You wobble off the skateboard in front of {child}'s friends. They're kind about it, which {child} finds even more embarrassing.",
            "failure": "You use teenage slang at the dinner table. {child} leaves the room, the house, possibly the country.",
            "critical_failure": "You attempt a trick on the school railings and land in the headteacher's flowerbed. {child} asks to change their surname.",
            "checks": {"social": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": -20, "health": "-XS"},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Give them space",
            "conduct": "kind",
            "description": "They'll come back around.",
            "critical_success": "A week later {child} sits at the kitchen table and tells you everything. The hair was 'a phase'. You're forgiven for breathing.",
            "success": "Two weeks later they ask for help with their homework. And then they stay to chat. It's a miracle.",
            "mild_success": "They come back around, but only to borrow money. Still, they say thanks without sighing. Progress.",
            "mild_failure": "You give them space, and they fill it with a drum kit. You hear more from them than ever, just not in words.",
            "failure": "You give them so much space they forget you live there.",
            "critical_failure": "You give them so much space they rent your spare room to a friend. You find out at breakfast.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rel_kid_science_fair"}]},
                    "success": "Two weeks later {child} asks, in a tiny voice, if you remember the science fair. You talk about it for an hour. It's a miracle.",
                    "critical_success": "{child} leaves a photo from the science fair on your pillow with 'ok you're not that bad' on the back.",
                }
            ],
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Embarrass them on purpose",
            "description": "If you're embarrassing anyway, commit.",
            "critical_success": "You do the robot at the school disco in a highlighter wig and are voted best parent. {child} pretends not to know you, smiling.",
            "success": "You show up at the school gates in a matching highlighter wig. Their friends think it's hilarious. {child}, secretly, does too.",
            "mild_success": "The wig gets a laugh from their friends, but {child} walks ten metres ahead of you for the rest of the week.",
            "mild_failure": "{child} spots the wig from the bus and ducks. They text you 'never again' with six full stops. A sulk, not a war.",
            "failure": "They don't speak to you for a month. The wig is burned in a small ceremony.",
            "critical_failure": "You wear the wig to parents' evening. The teacher mistakes you for a new pupil and gives you a detention. {child} watches you serve it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Family camping trip",
            "description": "No phones. No signal. Just nature.",
            "critical_success": "{child} catches a fish, lights the fire and laughs at your jokes. On the way home they share their headphones and let you sing along.",
            "success": "After two days of sulking they catch their first fish and can't stop grinning. Best holiday ever.",
            "mild_success": "{child} has a nice time, but only admits it to their friends, who tell you. You'll take it.",
            "mild_failure": "It drizzles all weekend and the tent leaks a little. {child} sulks, but you catch them toasting marshmallows with a grin.",
            "failure": "It rains for four days. The tent floats away. {child} says 'I told you so' 312 times.",
            "critical_failure": "A goose steals the tickets home. You're stranded two extra nights, and {child} spends them writing you a very detailed complaint.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_uncle_rons_caravan"]},
                    "success": "Uncle Ron's caravan is so embarrassing that {child} has to laugh. By the second day you're playing cards in it and they don't want to go home.",
                    "failure": "It rains for four days in Uncle Ron's caravan. {child} learns every smell it has and names them.",
                }
            ],
            "checks": {"health": 1, "social": 1},
            "effects": {"money": "-S", "happiness": "+M", "social": "+M"},
        },
        {
            "label": "Take them up in a saucer",
            "description": "Licensed and everything.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "{child} is silent all the way round the Moon, then says 'ok, you're cool' and denies it for ever after. You both know.",
            "success": "For one whole flight, {child} forgets to be unimpressed.",
            "mild_success": "{child} is impressed, but films the ground so nobody sees you.",
            "mild_failure": "You stall over the school. {child} puts a coat over their head.",
            "failure": "You clip the gym roof. {child} has never met you.",
            "critical_failure": "The autopilot takes you both to see a very dull moon rock for nine hours. {child} will mention it at your funeral.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
