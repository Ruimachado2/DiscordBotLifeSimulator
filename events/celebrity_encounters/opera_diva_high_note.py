# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_ottoline_gala [celebrity_encounters/ottoline_gala.py]: sing_the_duet on a win (in 5 to 14 days)
# --- End of story links ---

# The Diva in Aisle Seven

EVENT = {
    "id": "celeb_opera_diva_high_note",
    "title": "The Diva in Aisle Seven",
    "description": (
        "The world-famous opera singer Madame Ottoline Shrillwater is doing her weekly shop. When she finds the last jar of pickled onions, she sings a very high note and every bottle in the wine aisle explodes.\n\nShe turns to you, shining with joy. 'You! You look like you have a deep voice. Sing with me!' The shop manager is crying quietly behind the tills."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Sing the duet",
            "description": "Open your lungs. All the way.",
            "critical_success": "Your voices together make a trolley float in the air. Ottoline asks you at once to join her world tour, in a cape.",
            "success": "You hold the note for nine seconds. Shoppers applaud. Ottoline kisses you on both cheeks and calls you 'darling thunder'.",
            "mild_success": "You hold the note, but in a slightly different key. It's quite modern. Ottoline allows it.",
            "mild_failure": "Your voice cracks so badly that a baby in the trolley next to you bursts into tears, then laughter.",
            "failure": "You strain something important in your chest and have to be helped to a bench by the bakery.",
            "critical_failure": "You try to match her top note and something gives way inside. The last thing you hear is a lovely bit of applause.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L", "stress": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Burst a lung outsinging an opera diva in the frozen foods",
        },
        {
            "label": "Clap politely and back away",
            "description": "Supermarket opera is not for you.",
            "critical_success": "Ottoline loves a gracious audience. She sends you two free front-row tickets and a jar of her personal pickled onions.",
            "success": "You get away with your shopping and an excellent story for the pub.",
            "mild_success": "You escape, but with a ringing in your left ear for the rest of the day.",
            "mild_failure": "She follows you to the till, singing your name like opera. Everyone looks.",
            "failure": "She is very offended that you backed away and sings a sad opera song about you in the car park.",
            "critical_failure": "She hits a note of pure fury and your front window shatters. You live three streets away.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-M"},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Ask for the last jar of onions",
            "description": "You came here for pickled onions. So did she.",
            "critical_success": "She's so charmed by your nerve that she buys you a crate of them and names her next aria after you.",
            "success": "She hands it over with a dramatic sigh. You've never felt so powerful in a supermarket.",
            "mild_success": "She agrees to split the jar. You get the four smallest onions.",
            "mild_failure": "She hits a note that makes the jar explode in your hands. Vinegar everywhere.",
            "failure": "She challenges you to a sing-off for the jar. You lose. Badly. In front of the fish counter.",
            "critical_failure": "She has you banned from the supermarket, then every branch, then from onions in general. You're not sure how.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Offer to be her personal shopper",
            "description": "She clearly needs someone to carry the jars.",
            "critical_success": "She hires you at a fantastic wage. You spend a year jetting to opera houses carrying her onions in a velvet case.",
            "success": "She pays you handsomely for one afternoon of carrying bags and saying 'bravo'.",
            "mild_success": "She pays you in signed photographs, but there are a lot of them.",
            "mild_failure": "She makes you carry her to the car, too. And sing to her on the way.",
            "failure": "You drop her shopping. She weeps a note so high the car alarms on the whole street go off.",
            "critical_failure": "You're mistaken for her bodyguard and hit by a bouquet thrown by an overexcited fan. It was full of rocks.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"money": "+M", "stress": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Answer with your jingle voice",
            "description": "You have sung on Puddle FM radio.",
            "critical_success": "Old men take off their hats by the frozen peas. Ottoline takes off hers, and she was not wearing one.",
            "success": "She knows that voice. 'From the wireless!' she cries, and the aisle applauds you both.",
            "mild_success": "Lovely, apart from the word 'Puddle', which you still sing to everything.",
            "mild_failure": "You go flat and she carries on at you until you find the note.",
            "failure": "Your voice cracks, and so does a jar she had her eye on.",
            "critical_failure": "The shop's loudspeakers don't like your voice and screech until everyone leaves.",
            "conditions": {
                "happened": [
                    {"event": "radio_jingle", "option": "sing_it_yourself", "outcome": "win"}
                ]
            },
            "effects": {"happiness": "+M", "social": "+L"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
