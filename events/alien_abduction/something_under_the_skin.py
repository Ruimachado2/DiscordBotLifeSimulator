# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_alien_implant [alien_abduction/after_alien_implant.py]: leave_it_alone on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Something Under the Skin
# Follow-up to Lights in the Sky.

EVENT = {
    "id": "alien_implant",
    "conditions": {"flags": ["abducted"]},
    "weight": 2,
    "once": True,
    "title": "Something Under the Skin",
    "description": (
        "Ever since that night with the lights, you've had an itch "
        "behind your ear. Today you finally feel it: a small, hard "
        "lump under the skin. Sometimes it beeps.\n\n"
        "Also, your phone keeps picking up a radio station that "
        "doesn't exist."
    ),
    "options": [
        {
            "label": "See a doctor",
            "description": "Get it checked out properly.",
            "critical_success": "The doctor removes it in seconds. The silver dust clears up your dry skin on the way out. You leave feeling brand new.",
            "success": "The doctor removes it. It dissolves into silver dust in the dish.",
            "mild_success": "The doctor removes it, but it keeps beeping in the bin. The receptionist now crosses the road when you walk by.",
            "mild_failure": "The doctor can't find anything. The lump moves behind your other ear the moment you leave.",
            "failure": "The X-ray machine explodes. The bill does not.",
            "critical_failure": "The implant crashes the whole hospital's computers. You're sent home with a worse lump, the bill for the computers and somebody else's crutches.",
            "critical_failure_effects": {"health": -20},
            "money_lost": {"critical_failure": -90},
            "checks": {"money": 1},
            "effects": {"health": "+M", "stress": "-S", "money": "-XS"},
            "failure_sets": {"flags": ["alien_implant"]},
        },
        {
            "label": "Leave it alone",
            "description": "Maybe it's doing something useful.",
            "critical_success": "You can now do tax returns in your head and predict the weather to the minute. People start asking you for lottery numbers.",
            "success": "You can suddenly do complex maths in your head. Thanks, aliens!",
            "mild_success": "You become a maths genius, but only between 2 and 3 a.m. You keep very odd hours.",
            "mild_failure": "Your radio only plays static now, and you keep humming a tune nobody on Earth has heard before.",
            "failure": "You start speaking in a language nobody recognises. Including you.",
            "critical_failure": "You start speaking backwards, glowing faintly at night and receiving all of your neighbour's post.",
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"intelligence": "+L", "stress": "+S"},
            "choice_sets": {"flags": ["alien_implant"]},
        },
        {
            "label": "Sell it online",
            "description": "Someone will pay a fortune for this.",
            "critical_success": "A bidding war between three collectors and a museum makes you properly rich. The museum names a wing after your ear.",
            "success": "A collector pays a ridiculous amount. No questions asked.",
            "mild_success": "It sells, but the buyer insists on collecting it in person, which involves a long, awkward afternoon with tweezers.",
            "mild_failure": "Your listing is taken down because you can't sell body parts. Now every advert you see is for ear drops.",
            "failure": "Your buyer turns out to be a government agent with a lot of questions.",
            "critical_failure": "Your buyer turns out to be the aliens. They leave one-star feedback, take a deposit in the form of your kettle and say they'll be back for the implant.",
            "checks": {"intelligence": 1, "social": 1},
            "critical_success_effects": {"money": 3000},
            "effects": {"money": "+L", "stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "failure_sets": {"flags": ["alien_implant"]},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_returned_appendix"}]},
                    "success": "A collector pays a ridiculous amount and asks, in a flat voice, whether you've still got the appendix. No other questions.",
                    "failure": "Your buyer turns out to be a government agent with a file on you, your appendix and a lot of questions.",
                }
            ],
        },
        {
            "label": "Wrap your head in tin foil",
            "description": "Block the signal.",
            "critical_success": "The beeping stops, your phone gets perfect signal, and foil hats become a surprise fashion trend in your town.",
            "success": "The beeping stops. You've never felt so free.",
            "mild_success": "The beeping stops, but your hat now picks up the local taxi radio instead.",
            "mild_failure": "The beeping only gets quieter when you stand on one leg. You spend a lot of time on one leg.",
            "failure": "The signal gets louder. Also, people are staring.",
            "critical_failure": "The foil pulls the signal in. You now receive the signal, three radio stations and a cricket match, all at once.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "-XS"},
            "choice_sets": {"flags": ["alien_implant"]},
        },
    ],
}
