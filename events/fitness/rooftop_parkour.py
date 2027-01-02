# Parkour on the Multi-Storey

EVENT = {
    "id": "fitness_rooftop_parkour",
    "stages": ["teen", "young_adult"],
    "title": "Parkour on the Multi-Storey",
    "description": (
        "A group of teenagers in very baggy trousers has been doing parkour (running and jumping over buildings) at the multi-storey car park every evening. Today they wave you over.\n\n'We call this one the Leap of Doubt,' says their leader, pointing at a gap between level six and the roof of the bingo hall."
    ),
    "options": [
        {
            "label": "Take the Leap of Doubt",
            "description": "Run, jump, believe.",
            "critical_success": "You clear the gap with a forward roll and land on the bingo hall to a cheer from inside. Someone shouts 'HOUSE!', the bingo winner's word. You're a member of the group for ever.",
            "success": "You fly the gap and land like a cat. The crew gives you a nickname: 'Doubtless'.",
            "mild_success": "You make it, just, landing on your front with your legs dangling. The crew drags you up. It counts.",
            "mild_failure": "You jump, panic in the air and land in the bingo hall's gutter. You're rescued by a man with a ladder and a bingo pen.",
            "failure": "You come up short and drop onto the bingo hall's awning, then the bins, then the pavement.",
            "critical_failure": "You land on the bingo hall's roof window, which breaks, and you crash onto the bingo caller's table. The game stops.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-XXL"},
            "deadly": "Parkoured off level six of the multi-storey into the bingo",
            "sets": {"personality": {"daring": "+1"}, "flags": ["mood_pumped"]},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rebel_car_park_skate"}]},
                    "success": "You know this car park from the night the skaters dared you. You fly the gap and land like a cat. 'Doubtless,' they call you.",
                    "mild_success": "You make it. From up here you could swear a figure on a skateboard is still going round level two.",
                    "failure": "The car park has not finished with you. Awning, bins, pavement.",
                }
            ],
        },
        {
            "label": "Learn the basics on the kerb",
            "description": "Vaults, rolls and dignity, at ground level.",
            "critical_success": "You master a wall run on your first try. The crew are stunned and teach you everything they know.",
            "success": "A good hour of rolls and vaults. You ache everywhere, in a good way.",
            "mild_success": "You learn to vault a bench. You also learn that benches are harder than they look.",
            "mild_failure": "You roll and keep rolling, into the road, where a bus waits patiently for you to finish.",
            "failure": "You vault a bollard and catch your foot. You land on your chin in front of everyone.",
            "critical_failure": "You do a backflip off a bench for the first time and land on your own head. The crew calls your mum for you.",
            "critical_failure_effects": {"health": -35},
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Film them for the internet",
            "description": "Everyone wants a cameraman.",
            "critical_success": "Your footage is so good it ends up on a sports channel. The crew make you their official filmer and you're paid in respect and crisps.",
            "success": "Great shots. Your video does the rounds and you're the most popular person at the bus stop.",
            "mild_success": "Decent footage, but you filmed most of it in portrait. The crew sighs.",
            "mild_failure": "You step backwards for a better angle and fall into a skip.",
            "failure": "A security guard chases all of you off the car park and you're the slowest.",
            "critical_failure": "You drop your phone off level six. It lands on the security guard's car. He has your number now.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": -220},
        },
        {
            "label": "Go home and do push-ups",
            "description": "Fitness, but with a carpet underneath.",
            "critical_success": "Fifty push-ups, a plank and a strange sense of peace. You feel like you could jump any gap. You won't, but you could.",
            "success": "A solid workout in your bedroom. Nobody watching, nobody falling off anything.",
            "mild_success": "Twenty push-ups. Well, nineteen and a lie-down.",
            "mild_failure": "You pull a muscle doing a push-up. It takes some doing.",
            "failure": "Your face meets the carpet on the second push-up. Carpet burn on the nose.",
            "critical_failure": "You do a push-up straight into the leg of the bed. Big bruise, no glory.",
            "effects": {"fitness": "+S", "stress": "-S"},
        },
        {
            "label": "Use your rope arms",
            "description": "You once touched the sports hall ceiling.",
            "critical_success": "You go up the bingo hall drainpipe hand over hand and they make you their leader on the spot.",
            "success": "Up, over and across with arms that remember that rope. They're deeply impressed.",
            "mild_success": "You get there, slowly, hugging quite a lot of drainpipe.",
            "mild_failure": "Your arms stopped remembering at about halfway.",
            "failure": "The drainpipe comes away with you attached.",
            "critical_failure": "You climb so high into the dark that someone has to ask you to come down.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M"},
            "conditions": {
                "happened": [
                    {
                        "event": "fitness_endless_rope",
                        "option": "climb_to_the_very_top",
                        "outcome": "big_win",
                    }
                ]
            },
        },
    ],
}
