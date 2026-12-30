# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_buttered_toast_experiment [food_disasters/after_food_buttered_toast_experiment.py]: call_it_a_science_experiment on a win (in 2 to 8 days)
#   after_food_buttered_toast_experiment_badly [food_disasters/after_food_buttered_toast_experiment_badly.py]: call_it_a_science_experiment on a loss (in 2 to 8 days)
# --- End of story links ---

# The Buttered Toast Problem

EVENT = {
    "id": "food_buttered_toast_experiment",
    "title": "The Buttered Toast Problem",
    "description": "Your toast has fallen off the plate. Obviously, it has landed butter side down. But there is something strange about the way it landed: it is not on the floor, it is hovering about an inch above it.\n\nThe toast spins very slowly. You are fairly sure it is thinking.",
    "options": [
        {
            "label": "Try to catch it",
            "text_variants": [
                {
                    "conditions": {"flags": ["toaster_grudge"]},
                    "success": "You snatch it out of the air before it can report back to the toaster.",
                    "failure": "The toast twists and slaps you with a smack of butter. Across the kitchen, the toaster's light glows.",
                }
            ],
            "description": "Fast hands. Faster breakfast.",
            "critical_failure": "You dive for the toast and land in the butter dish. You and the floor are now both greasy, and the toast has gone.",
            "failure": "You grab the toast, but it twists in your hand and slaps you across the face with a smack of butter.",
            "mild_failure": "You catch the toast. It's cold, buttery and slightly sticky. You eat it anyway, with a grim face.",
            "mild_success": "You catch the toast. A few crumbs fly. You eat it with pride and feel like a goalkeeper.",
            "success": "You snatch the toast out of the air in one swift move. It's still warm. Victory tastes of butter.",
            "critical_success": "You catch the toast, flip it and eat it in one smooth move. Three people applaud and a cat nods once.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+S", "fitness": "+XS"},
        },
        {
            "label": "Call it a science experiment",
            "description": "Observe. Measure. Possibly weep.",
            "critical_failure": "You conduct a full test with 40 slices of toast and the kitchen ends up buried in bread. The toast is smug about it.",
            "failure": "Your results are inconclusive, and the butter is everywhere. You write 'more toast needed' on a napkin.",
            "mild_failure": "You discover that toast lands butter-side down 51 percent of the time, which is no use to anyone.",
            "mild_success": "You notice that toast lands butter-side down more often on your best rug. A small breakthrough for science.",
            "success": "You draft a very short paper on toast and send it to a university. They reply with a polite thank-you.",
            "critical_success": "A passing scientist spots your work and offers you a small grant, enough for several loaves and a nice jar of jam.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Leave the toast hovering",
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "Your toaster calls up to it, proudly. The toast floats home, lands butter-side up and waits to be praised.",
                    "failure": "The toaster tries to call it back. The toast drifts off into the garden like a child leaving home.",
                }
            ],
            "description": "If it wants to float, let it float.",
            "critical_failure": "The toast floats up to the ceiling and attaches itself there with butter. It is still there. It can see you.",
            "failure": "The toast drifts off into the garden. A seagull takes it. A rival toast hovers in its place.",
            "mild_failure": "The toast floats around for an hour and settles on the shelf. You don't touch it. It does not touch you.",
            "mild_success": "The toast hovers quietly in the corner and you make another slice. A tense, slightly cosy breakfast.",
            "success": "The toast floats down, lands butter-side up and sits there looking proud. You admire its courage.",
            "critical_success": "The toast lands butter-side up, then somehow butters itself again. It's a good toast. You feel strangely blessed.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Put jam on it and carry on",
            "description": "Be brave. Be breakfast.",
            "critical_failure": "You slather on jam and the toast thanks you by getting indigestion. So do you, an hour later. It's tough all round.",
            "failure": "The jam slides off and lands on your shoe. You eat the toast and wear a jam shoe all day.",
            "mild_failure": "The toast is fine, if a bit fluffy. You've had worse breakfasts, but not many.",
            "mild_success": "The toast tastes like victory and jam. The floor is not entirely clean, but nobody tells.",
            "success": "You eat the toast in peace and feel quietly brave. The day opens up kindly.",
            "critical_success": "You eat the toast and, somehow, it's the best toast of your life. You tell the story at three parties.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
    ],
}
