# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_astronaut_night_bus [celebrity_encounters/after_celeb_astronaut_night_bus.py]: ask_for_her_autograph on a win (in 2 to 8 days)
#   after_celeb_astronaut_night_bus_badly [celebrity_encounters/after_celeb_astronaut_night_bus_badly.py]: ask_for_her_autograph on a loss (in 2 to 8 days)
# --- End of story links ---

# The Astronaut on the Night Bus

EVENT = {
    "id": "celeb_astronaut_night_bus",
    "title": "The Astronaut on the Night Bus",
    "description": (
        "On the last bus home you sit next to Commander Penelope Starling, "
        "the retired astronaut from every school poster you ever had.\n\n"
        "She's eating chips and tells you she's built her own rocket in a "
        "lock-up behind the bowling alley. 'It's mostly biscuit tins,' she "
        "says. 'Launch is at dawn. I've got a spare seat.'"
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Take the spare seat",
            "description": "When will you get another chance?",
            "critical_success": "You orbit the Earth twice, wave at the Moon and land in a duck pond in Norfolk. You're a national hero by lunchtime.",
            "success": "You make it to the edge of space and back. You see the whole country from above. It's very small and you love it.",
            "mild_success": "You get as high as a cloud before the biscuit tins come loose. Still the best view you've ever had.",
            "mild_failure": "The rocket goes sideways and lands on the bowling alley roof. You're both banned from bowling.",
            "failure": "The rocket gets you as far as the next town, then drops you on a roundabout. Your back will never be the same.",
            "critical_failure": "The rocket goes up beautifully and keeps going. The biscuit tins weren't meant for re-entry.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "stress": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Went to space in a rocket made of biscuit tins",
        },
        {
            "label": "Ask for her autograph",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_signed_helmet"]},
                    "success": "She already signed you a helmet, she remembers. She adds a little drawing of a rocket to your bus ticket to make the set.",
                    "failure": "The bus brakes and you sign her face by accident. 'First the maths, now this,' she says, very gracious about it.",
                }
            ],
            "description": "Your eight-year-old self would never forgive you otherwise.",
            "critical_success": "She signs your arm, your bus ticket and your chips, then gives you a real bit of Moon rock from her pocket.",
            "success": "She signs your bus ticket with a little drawing of a rocket. You'll frame it.",
            "mild_success": "She signs it, but on the back of a receipt for sixteen biscuit tins.",
            "mild_failure": "The pen runs out halfway through. You have 'Penel' and a smudge.",
            "failure": "The bus brakes hard and you sign her face by accident. She is very gracious about it, considering.",
            "critical_failure": "You drop the pen, she bends to get it, and you both bang heads. You see stars. Not the right kind.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Help her check the maths",
            "description": "You did get a B in maths.",
            "critical_success": "You spot a mistake that would have sent her to Belgium. She names a small crater after you as a thank-you and gives you her signed helmet.",
            "success": "You go through her sums together on a napkin. She says you've got 'the right stuff'.",
            "mild_success": "You find one error and add two new ones. She thanks you anyway.",
            "mild_failure": "You realise the maths is in a language you've never seen. You nod a lot.",
            "failure": "You confidently correct a sum that was already right. The launch goes well, but the rocket now lands in a sewage works.",
            "critical_failure": "Your 'fix' sends the rocket into the bowling alley. Penelope never mentions you in her memoirs.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "sets": {"flags": ["mood_inspired"]},
            "critical_success_sets": {"flags": ["item_signed_helmet"]},
        },
        {
            "label": "Get off at the next stop",
            "description": "This is not normal night-bus chat.",
            "critical_success": "You get home safely, sleep brilliantly, and the next morning see her rocket streak across the sky. You wave from your bed.",
            "success": "You walk home under the stars and feel quite peaceful about it all.",
            "mild_success": "You get off one stop early and walk an extra mile, but it's a nice night.",
            "mild_failure": "You get off at the wrong stop and spend an hour lost on an industrial estate.",
            "failure": "The stop you get off at is the lock-up. She thinks you've come to help. You spend all night handing her biscuit tins.",
            "critical_failure": "You miss the last stop and the bus takes you to the depot. You're locked in until 6am with a broken heater.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Drive her to a proper launch site",
            "description": "Somewhere with fewer bins. You've got a licence.",
            "critical_success": "You find the perfect empty field. The launch is flawless, and on landing she gives you the best seat in her memoirs and half the advance.",
            "success": "A lovely night drive with a rocket on the roof. She launches safely and waves as she goes.",
            "mild_success": "You take a wrong turn and launch from a supermarket car park. It mostly works.",
            "mild_failure": "The rocket doesn't fit under the railway bridge. A dent in both.",
            "failure": "You're stopped by police with a biscuit-tin rocket on the roof rack. It's a long night.",
            "critical_failure": "You brake hard and the rocket goes without either of you, through the lock-up wall.",
            "conditions": {"experiences": ["driving"]},
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
