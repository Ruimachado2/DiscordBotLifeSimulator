# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_pogo_commute [daredevils/after_dare_pogo_commute.py]: pogo_all_the_way_to_town on a win (in 2 to 8 days)
#   after_dare_pogo_commute_badly [daredevils/after_dare_pogo_commute_badly.py]: pogo_all_the_way_to_town on a loss (in 2 to 8 days)
# --- End of story links ---

# The Pogo Commute

EVENT = {
    "id": "dare_pogo_commute",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Pogo Commute",
    "description": (
        "At a car boot sale you win a pogo stick for a pound. It is the "
        "colour of a traffic cone and it has a small bell.\n\n"
        "Your bus is cancelled, the town is two miles off and the stick is "
        "right there, saying nothing in a very persuasive way."
    ),
    "options": [
        {
            "label": "Pogo all the way to town",
            "description": "Boing. Boing. Boing.",
            "critical_success": "You bounce down the high street in rhythm, overtake a cyclist and arrive early. A man at the bus stop gives you a small round of applause.",
            "success": "It takes every muscle you own but you get there, sweaty and delighted, before the next bus would have.",
            "mild_success": "You arrive late, wobbly, and having stopped four times for a lean on a postbox. It still counts.",
            "mild_failure": "You make it a mile before your legs give up. The last stretch is on foot, carrying the stick like a sulky umbrella.",
            "failure": "The stick catches a kerb and you land in a hedge. You ring the bell in despair.",
            "critical_failure": "You bounce straight onto a zebra crossing just as the lollipop lady steps out. She tells you off in a way you will remember for years.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "happiness": "+M", "health": "-XS"},
        },
        {
            "label": "Use it only on the quiet bits",
            "description": "Pogo and walk, in turns.",
            "critical_success": "The system works so well you cross the whole route in a lovely mix of bounce and stroll. A dog tries to join in.",
            "success": "You take turns sensibly and arrive pleased, only a little out of breath.",
            "mild_success": "It is slower than the bus would have been but a good deal more interesting.",
            "mild_failure": "You keep forgetting which part is the quiet bit and bounce through two school gates. A caretaker waves a mop.",
            "failure": "You swap legs mid-bounce and twist an ankle. You limp on with the stick as a crutch.",
            "critical_failure": "A quiet bit turns out to be someone's wedding photo. You are in the album, mid-air, in the background.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Wait for the next bus",
            "description": "Sensible. Dull. Warm.",
            "critical_success": "The next bus arrives at once, empty, with a driver who plays soft jazz. You get a window seat and a perfect afternoon.",
            "success": "The bus turns up after twenty minutes and you read a whole chapter. You are quietly pleased with yourself.",
            "mild_success": "The bus is late but arrives. You sit, you ride, you get off. Nothing exciting, nothing wrong.",
            "mild_failure": "The next bus is full of school children and loud crisps. You stand all the way.",
            "failure": "The next bus is also cancelled. You stand at the stop for an hour and watch the pogo stick in disappointment.",
            "critical_failure": "The bus drives past without stopping and splashes you from head to foot. The pogo stick would not have done that.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "success": "You can drive, and you are still standing at a bus stop with a pogo stick. The bus turns up and you read a whole chapter.",
                    "mild_failure": "You spend the wait thinking about the driving test you passed to avoid exactly this. The bus is late, as if to annoy you.",
                    "failure": "The next bus is cancelled too. You can drive, you think, for an hour, while the pogo stick watches.",
                },
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "-XS"},
        },
        {
            "label": "Teach a small child to pogo",
            "description": "Pass on the wonder.",
            "critical_success": "A child on the corner picks it up in minutes and bounces off into the sunset, thrilled. Their parent brings you a flapjack.",
            "success": "The child learns three bounces and laughs, and their gran says they're a genius. You feel a warm glow.",
            "mild_success": "The child gets one bounce, then sits on the pavement and eats a crisp. Still progress.",
            "mild_failure": "The child is not interested and prefers your bell. You hand it over, reluctantly.",
            "failure": "The child pogos straight into a bush and you have to explain it to their gran.",
            "critical_failure": "The child pogos directly into the parent's shopping and eggs go everywhere. You pay for the lot, including a surprisingly expensive cheese.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "critical_failure_effects": {"social": -20},
            "money_lost": {"critical_failure": -60},
        },
    ],
}
