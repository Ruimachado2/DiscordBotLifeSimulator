# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_inflatable_gorilla [freak_accidents/after_freak_inflatable_gorilla.py]: grab_the_nearest_railing_and_shout on a win (in 2 to 8 days)
#   after_freak_inflatable_gorilla_badly [freak_accidents/after_freak_inflatable_gorilla_badly.py]: grab_the_nearest_railing_and_shout on a loss (in 2 to 8 days)
# --- End of story links ---

# A giant inflatable advertising gorilla breaks free from a car showroom.

EVENT = {
    "id": "freak_inflatable_gorilla",
    "title": "The Gorilla Is Loose",
    "description": (
        "The car showroom's giant inflatable gorilla has snapped its ropes. It's six storeys "
        "tall, bright purple and drifting down the dual carriageway, bouncing off lorries. "
        "Its trailing rope has just wrapped itself round {name}'s ankle.\n\n"
        "The gorilla starts to rise."
    ),
    "options": [
        {
            "label": "Climb up the rope and ride it",
            "description": "If you're going up, you might as well enjoy the view.",
            "critical_success": "You ride the gorilla across the county waving at everyone. You land in a field and become a local legend.",
            "success": "You climb on top and steer it down into the showroom car park. The manager gives you a free valet.",
            "mild_success": "You hang on until it snags on a church spire and the fire brigade gets you down.",
            "mild_failure": "You slip down the rope and land in a hedge, with burns on both hands.",
            "failure": "You slip off the gorilla's head and fall into the car park.",
            "critical_failure": "The gorilla goes very, very high, and you go with it.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Carried off by a giant inflatable gorilla",
        },
        {
            "label": "Kick the rope off your ankle",
            "description": "Quick, before your feet leave the ground.",
            "critical_success": "One flick and you're free. The gorilla floats off. You do a small victory dance.",
            "success": "You wriggle free just in time and drop onto the verge. Grass stains, nothing worse.",
            "mild_success": "You get free a metre up and land in a heap. Fine.",
            "mild_failure": "You get free two metres up and land badly on the kerb.",
            "failure": "You get free quite a lot of metres up.",
            "critical_failure": "You get free very high up indeed.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Fell off an inflatable gorilla at a great height",
        },
        {
            "label": "Pop it with your keys",
            "description": "It's a balloon. Balloons have a weakness.",
            "critical_success": "You stab it and it deflates with a long, rude noise, lowering you gently onto a car bonnet. Applause.",
            "success": "You pop it. It sinks slowly and drapes over the roundabout. You walk away from underneath.",
            "mild_success": "It deflates slowly, and you're stuck under a purple tarpaulin for a while.",
            "mild_failure": "It deflates on top of you. It's very heavy for a balloon.",
            "failure": "It shoots off like a deflating balloon with you attached, then drops you.",
            "critical_failure": "The showroom bills you for the gorilla.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-M", "money": "-S"},
        },
        {
            "label": "Grab the nearest railing and shout",
            "description": "Anchor yourself and wait for rescue.",
            "critical_success": "Half the road stops to help pull you and the gorilla down. Everyone ends up in the pub together.",
            "success": "A passing lorry driver helps untangle you. Lovely man.",
            "mild_success": "You're freed eventually, with a very long ankle.",
            "mild_failure": "You hold the railing for an hour. Nobody stops. Your arms are jelly.",
            "failure": "The railing comes loose. You and it are dragged down the road a bit.",
            "critical_failure": "You end up on the evening news as 'Gorilla Person'. It sticks.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "social": "-S"},
        },
        {
            "label": "Fly it like a saucer",
            "description": "Lean, tilt, think calm thoughts.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "You loop the showroom, set the gorilla down on its own pegs and are offered a job. Somewhere round the back of the Moon, your old instructor is proud.",
            "success": "It handles like a slow, purple saucer. You park it neatly in the showroom car park.",
            "mild_success": "You land it across three parking spaces. The examiner would have failed you, but you're down.",
            "mild_failure": "There are no controls. You keep reaching for them.",
            "failure": "You try a saucer manoeuvre. The gorilla does it upside down, without you in mind.",
            "critical_failure": "You engage warp. There is no warp. There is a lorry.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-L"},
        },
    ],
}
