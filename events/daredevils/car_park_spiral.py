# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_car_park_spiral [daredevils/after_dare_car_park_spiral.py]: film_someone_else_doing_it on a win (in 2 to 8 days)
#   after_dare_car_park_spiral_badly [daredevils/after_dare_car_park_spiral_badly.py]: film_someone_else_doing_it on a loss (in 2 to 8 days)
# --- End of story links ---

# The Car Park Spiral

EVENT = {
    "id": "dare_car_park_spiral",
    "stages": ["teen", "young_adult"],
    "title": "The Car Park Spiral",
    "description": (
        "The multi-storey car park by the cinema has a spiral ramp from the "
        "roof to the ground. It is closed for the night, the barrier is up, "
        "and somebody has left a skateboard against the pay machine.\n\n"
        "Nobody is watching. This, you suspect, is how every good story starts."
    ),
    "options": [
        {
            "label": "Skate the whole spiral",
            "description": "Seven floors of pure downhill.",
            "critical_success": "You ride every bend perfectly and shoot out onto the street as the cinema doors open. The queue cheers like you planned it.",
            "success": "A long, fast, exciting ride that ends with you rolling to a stop by the trolley bay. You have never felt so alive.",
            "mild_success": "You wobble round the bends, brake with your trainer a lot and arrive wheezing but whole.",
            "mild_failure": "You jump off on floor three and walk down the rest, pushing the board and trying to look like that was the plan.",
            "failure": "A drain cover catches the wheel and you skid the last two floors on your bottom. Your trousers are ruined.",
            "critical_failure": "You roll into the pay machine, which beeps, prints a ticket and refuses to let you leave until you have paid for the evening.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "health": "-S", "social": "+S"},
            "money_lost": {"critical_failure": "-S", "failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "fitness_rooftop_parkour"}],
                        "not_happened": [
                            {
                                "event": "fitness_rooftop_parkour",
                                "option": "go_home_and_do_push_ups",
                            }
                        ],
                    },
                    "success": "The same multi-storey where the parkour crew meet, and you know every corner. A long, exciting ride to the trolley bay.",
                    "mild_success": "The baggy-trousered parkour crew watch you wobble down and politely look elsewhere.",
                    "failure": "The parkour crew have left chalk marks all over level two. You follow the wrong one and skid the last two floors on your bottom.",
                },
            ],
        },
        {
            "label": "Go down by lift, carrying the board",
            "description": "A sensible middle way.",
            "critical_success": "In the lift you meet someone with a bigger skateboard and a better story. You swap numbers and ride together the next day.",
            "success": "You ride the last two floors with style, having saved your knees. A security guard nods with respect.",
            "mild_success": "The lift is slow and smells of chips, but you reach the ground with all your parts.",
            "mild_failure": "The lift stops at every floor and each time the doors open you stand there with a skateboard looking guilty.",
            "failure": "The lift gets stuck between floors. You wait twenty minutes for help and your board starts to feel heavy.",
            "critical_failure": "The lift opens onto the cinema's staff entrance. Three employees in waistcoats ask what the board is for and why you are there.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "happiness": "-XS", "social": "+XS"},
        },
        {
            "label": "Give the skateboard back to the pay machine",
            "description": "Leave it where it was.",
            "critical_success": "The owner returns just as you put it down, thanks you warmly and gives you a pizza voucher for being honest.",
            "success": "You leave it leaning neatly against the machine. You feel unusually good and slightly bored.",
            "mild_success": "You walk home feeling you did the right thing, but your feet still want to skate.",
            "mild_failure": "As you turn, you spot a bigger car park across the road with a better spiral. Regret settles in.",
            "failure": "The owner arrives, thinks you were stealing it and chases you for two streets.",
            "critical_failure": "The board rolls off on its own, down the whole spiral, and you hear it going all the way. Someone assumes you did it.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Film someone else doing it",
            "description": "You hold the phone. They take the risk.",
            "critical_success": "The clip is steady, fast and funny and gets shared by a skate shop. You are credited as the filmmaker.",
            "success": "A friend does the run and you catch every bend. The video does well among people you know.",
            "mild_success": "The footage is shaky but you hear the rider screaming joyfully the whole way down.",
            "mild_failure": "You film the first floor and then your phone dies. The rider does the rest unrecorded and is furious.",
            "failure": "You film mostly your own thumb. The rider calls it art and does not mean it kindly.",
            "critical_failure": "You drop the phone down the stairwell. It lands in a puddle and a pigeon sits on it. You have to buy them a new one.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": -150},
            "critical_failure_effects": {"happiness": -15},
        },
    ],
}
