# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_rock_legend_next_door [celebrity_encounters/after_celeb_rock_legend_next_door.py]: join_the_jam_session on a win (in 2 to 8 days)
#   after_celeb_rock_legend_next_door_badly [celebrity_encounters/after_celeb_rock_legend_next_door_badly.py]: join_the_jam_session on a loss (in 2 to 8 days)
#   celeb_rock_legend_gig [celebrity_encounters/rock_legend_gig.py]: become_his_best_mate on a win (in 5 days)
# --- End of story links ---

# The Rock Legend Next Door

EVENT = {
    "id": "celeb_rock_legend_next_door",
    "title": "The Rock Legend Next Door",
    "description": (
        "Grizzle Thornbury, singer of the famous 1970s rock band Velvet Marmalade, has bought the house next door. He has retired to 'live quietly'.\n\nIt is 3am. He is on his roof playing a guitar joined to a set of bagpipes, and fireworks are going off in his greenhouse. He waves at you. He seems lovely."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Join in the music",
            "key": "join_the_jam_session",
            "description": "You still have that tambourine somewhere.",
            "critical_success": "Your tambourine playing makes Grizzle cry. Velvet Marmalade start again with you on tambourine and sell out a comeback tour.",
            "success": "You play until the sun comes up. Grizzle calls you 'a cosmic brother' and gives you a signed gold record.",
            "mild_success": "You keep time, mostly. Grizzle says you have 'potential' and offers you a biscuit.",
            "mild_failure": "Your tambourine falls off the roof and into his fish pond. The fish don't like it.",
            "failure": "You knock over the greenhouse fireworks. The whole street gets a surprise light show and you lose your eyebrows.",
            "critical_failure": "The bagpipe guitar makes a screech so loud that every window on the road breaks. The neighbours' group sends the bill to you, not him.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": -250},
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+L"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Complain to the council",
            "description": "There must be a form for rock gods.",
            "critical_success": "The council sends an officer, who turns out to be Grizzle's biggest fan. He agrees to stop at midnight if the officer can have a selfie.",
            "success": "The council issues a 'Quiet Hours for Legends' notice. Grizzle frames it and actually obeys it.",
            "mild_success": "He agrees to play the bagpipe-guitar at half volume, which is still quite loud.",
            "mild_failure": "The council writes back that rock music is a protected noise, part of our history. They send a leaflet too.",
            "failure": "Grizzle writes a song about you called 'The Grumbler at Number Twelve'. It goes to number one.",
            "critical_failure": "The song about you wins a lifetime achievement award. He thanks you in his speech. On television. By your full address.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Buy earplugs and accept your fate",
            "description": "Earplugs are cheaper than moving house.",
            "critical_success": "The earplugs are so good you sleep better than you have in years. You start wearing them to family dinners.",
            "success": "You sleep through it and wake up to a food basket on the doorstep, thanking you for 'putting up with me'.",
            "mild_success": "You sleep, but dream about bagpipes. Better than being awake for them.",
            "mild_failure": "The earplugs don't cover the pyrotechnics. Every few minutes your bedroom is lit up purple.",
            "failure": "The earplugs get stuck. You spend a deaf morning at the walk-in clinic shouting 'PARDON?'.",
            "critical_failure": "One earplug is never seen again. The doctor says it may have gone 'further in'. You hear bagpipes forever.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "money": "-XS"},
        },
        {
            "label": "Become his best mate",
            "description": "He looks lonely up on that roof.",
            "critical_success": "You become inseparable. Grizzle leaves you his vintage leather trousers in his will and teaches you to ride a motorbike badly.",
            "success": "You spend a lovely afternoon hearing stories about a tour bus, a llama and a duchess. He gives you a free ticket to everything, and mentions a gig on Saturday.",
            "mild_success": "He's lovely, but he tells the same llama story four times.",
            "mild_failure": "He takes you to his 'quiet local' and you're not home until Wednesday.",
            "failure": "He makes you his helper on tour and you have to carry heavy speakers up a ladder at 4am.",
            "critical_failure": "He lends you his famous leather trousers, which turn out to be cursed. They walk you into the sea.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "followup": {"event": "celeb_rock_legend_gig", "in_days": 5},
        },
    ],
}
