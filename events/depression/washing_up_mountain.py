# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_depression_washing_up [depression/after_depression_washing_up.py]: paper_plates_for_a_week on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Washing-Up Mountain

EVENT = {
    "id": "depression_washing_up",
    "conditions": {"flags": ["depressed"]},
    "weight": 2,
    "title": "The Washing-Up Mountain",
    "description": (
        "The sink has been full for a while. Then the worktop. Now you're eating cereal out of a measuring jug, with a fork, because it's the last clean thing in the house.\n\nThe pile of washing-up is huge."
    ),
    "options": [
        {
            "label": "Wash just five things",
            "description": "Not all of it. Five. Then stop.",
            "critical_success": "Five turns into ten, ten turns into the lot, and somewhere in there you start singing along to the radio. You eat dinner off a real plate.",
            "success": "Five things, washed and dried. A bowl, a spoon, two mugs and a plate. Tonight you eat properly.",
            "mild_success": "You do three, which is more than none. You don't need the measuring jug tonight.",
            "mild_failure": "You run the water, then stand looking at it until it goes cold. Maybe tomorrow.",
            "failure": "The first pan is covered in burnt food you can't scrub off, and you give up.",
            "critical_failure": "You reach into the sink and find a mug with so much mould that it has a beard. You leave the kitchen and shut the door.",
            "difficulty": "easy",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "sets": {"gloom": "-2"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Put a podcast on and do the lot",
            "description": "Headphones in, sleeves up, no thinking.",
            "critical_success": "Two hours, one podcast about medieval cheese, and a kitchen that sparkles. You stand in the doorway admiring it like a painting.",
            "success": "It takes all evening, but it's done. The kitchen's yours again, and you learned a lot about shipwrecks.",
            "mild_success": "You get through most of it before the podcast ends. You leave the pans to soak.",
            "mild_failure": "You get halfway, then the podcast gets sad and so do you. The other half can wait.",
            "failure": "You start well but soon get tired, and the half-done pile feels worse than the full one.",
            "critical_failure": "You do the lot, then knock the drying rack over. Everything you washed is now on the floor, in pieces.",
            "difficulty": "hard",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "sets": {"gloom": "-3"},
            "failure_sets": {"gloom": "+1"},
            "failure_effects": {"happiness": "-XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask someone to keep you company",
            "description": "You wash, they dry, nobody judges.",
            "critical_success": "Your friend comes over with a tea towel over their shoulder and stories you haven't heard. The washing-up is done in no time, and you laugh more than you have all month.",
            "success": "They dry, you wash, and you talk about nothing much. It's done before you notice.",
            "mild_success": "They can't come round, but they stay on the phone while you wash up. It's easier with a voice in the room.",
            "mild_failure": "You send the message, then delete it before they read it. It felt too silly to ask.",
            "failure": "They're busy tonight. It's not personal, but it feels it.",
            "critical_failure": "They come round, see the kitchen, and open the back door 'for some air'. You both pretend it's not the smell.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} dries, you wash, and you talk about nothing much. It's done before you notice.",
                    "mild_success": "{partner} comes and sits on the worktop, mostly eating biscuits. It helps anyway.",
                    "failure": "{partner} is busy tonight. It's not personal, but it feels it.",
                }
            ],
        },
        {
            "label": "Paper plates for a week",
            "description": "Give up for now. The washing-up can wait.",
            "critical_success": "Paper plates, no guilt, and a week off from the sink. By Friday you feel rested enough to tackle it, and you do.",
            "success": "You stop looking at the sink and eat off paper plates. One less thing to worry about.",
            "mild_success": "It's not a fix, but it's a bit less to think about.",
            "mild_failure": "Paper plates are a good idea until you try to eat soup off one.",
            "failure": "The sink is still there every time you make a cup of tea. It's very hard to ignore a mountain.",
            "critical_failure": "The paper plates are the cheap ones. Your beans go through one and straight into your lap.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
        },
    ],
}
