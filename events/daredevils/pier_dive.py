# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_pier_dive [daredevils/after_dare_pier_dive.py]: read_the_sign_out_loud on a win (in 2 to 8 days)
#   after_dare_pier_dive_badly [daredevils/after_dare_pier_dive_badly.py]: read_the_sign_out_loud on a loss (in 2 to 8 days)
# --- End of story links ---

# Diving off the end of the pier. Is the tide in? Nobody checked.

EVENT = {
    "id": "dare_pier_dive",
    "title": "Off the End of the Pier",
    "description": (
        "It's a hot day at the seaside and the lads are daring each other to dive off the end of the pier. There's a sign that says 'NO DIVING'. Underneath someone has written 'cowards'. Nobody can agree whether the tide is in or out.\n\n{name}, you're standing on the railing. A seagull is placing bets."
    ),
    "stages": ["teen", "young_adult", "adult"],
    "options": [
        {
            "label": "Do a swan dive",
            "description": "Arms out. Elegant. Terrifying.",
            "critical_success": "A perfect dive. Barely a splash. Holidaymakers hold up scorecards: all tens.",
            "success": "A lovely dive into deep water. You surface to cheers and a free ice cream.",
            "mild_success": "A wobbly dive and a belly-flop finish, but the water was deep. You're fine.",
            "mild_failure": "The tide was half in. You hit the sand under a metre of water. Ouch.",
            "failure": "The tide was out. You land in very wet sand at very high speed.",
            "critical_failure": "The tide was out. Very out.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Dived off the pier without checking the tide",
            "sets": {"personality": {"daring": "+1"}},
            "failure_sets": {"personality": {"daring": "-1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_gills"]},
                    "success": "Deep water, and you're in no hurry to come up. When you finally surface, people have started to worry, then cheer.",
                    "failure": "The tide was out. Gills are no help at all on wet sand.",
                },
            ],
        },
        {
            "label": "Cannonball",
            "description": "Maximum splash. Not very pretty.",
            "critical_success": "Your cannonball soaks a whole group of men on a pedalo. They cheer and buy you a bag of chips.",
            "success": "Huge splash. The crowd roars. You climb the ladder a hero.",
            "mild_success": "A decent splash. Cold water, warm applause.",
            "mild_failure": "You land on a jellyfish. The jellyfish is also upset.",
            "failure": "You land on a pedalo.",
            "critical_failure": "You land on the lifeboat, during a launch.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Cannonballed into a lifeboat launch",
        },
        {
            "label": "Climb down the ladder like a sensible person",
            "description": "Same water, fewer bones broken.",
            "critical_success": "You climb down to the water and find a lost gold ring on the bottom rung. It's yours now.",
            "success": "A gentle swim. Nobody's impressed, but you have a lovely time.",
            "mild_success": "A cold swim. You get out shivering but pleased with yourself.",
            "mild_failure": "The ladder is covered in seaweed. You slip off it into the sea.",
            "failure": "A crab grabs your toe on the bottom rung and won't let go.",
            "critical_failure": "The crowd boos you all the way down the ladder and all the way back up.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Read the sign out loud",
            "description": "It says no diving. It's the law.",
            "critical_success": "Your speech about water safety is so moving that a lifeguard hires you on the spot.",
            "success": "Everyone climbs down, grumbling. You may have saved a life today.",
            "mild_success": "Half of them listen. The other half say you're no fun.",
            "mild_failure": "Nobody listens. Someone pushes you in for being boring.",
            "failure": "They throw you in, then the sign.",
            "critical_failure": "You're thrown in, and the tide was out.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "health": "-S"},
        },
    ],
}
