# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   dare_bath_league [daredevils/bath_league.py]: ride_the_bath_lying_down, add_a_sail on a win (in 6 to 14 days)
# --- End of story links ---

# Bathtub Luge

EVENT = {
    "id": "dare_bathtub_luge",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Bathtub Luge",
    "description": (
        "The allotment has forty-one concrete steps, a very old cast-iron bath "
        "and a man called Norman who says nobody has ever gone down them "
        "inside it.\n\n"
        "A small crowd has gathered with flasks. Somebody has brought a stopwatch."
    ),
    "options": [
        {
            "label": "Ride the bath, lying down",
            "description": "Aerodynamic. Allegedly.",
            "critical_success": "You hurtle down in record time and shoot through the allotment gate without touching a single marrow. Norman names a runner bean after you.",
            "success": "A fast, clanging run, and you stop neatly in the compost heap. The stopwatch man announces a new record and looks quite emotional.",
            "mild_success": "You get to the bottom in one piece, a bit rattled and smelling of old soap. The crowd claps politely.",
            "mild_failure": "The bath spins halfway down and you finish the run facing backwards, apologising to a leek.",
            "failure": "You hit step nineteen, the bath tips and you slide the rest of the way on your back. Your coat does not survive.",
            "critical_failure": "The bath misses the bend, clears the hedge and keeps going until it meets the water tower. You meet it first. Norman retires the event in your honour.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "health": "-S", "social": "+S"},
            "money_lost": {"failure": "-S"},
            "deadly": "Took a bath at forty miles an hour",
        },
        {
            "label": "Add a sail",
            "description": "A bed sheet, a broom, hope.",
            "critical_success": "The sail catches a perfect gust and you glide the whole length like a very clean viking. The crowd demands a second run.",
            "success": "The sheet billows and you go down in style, steering by leaning. Norman says it is cheating but takes a photo.",
            "mild_success": "The sail mostly stays up and you coast down at a stately pace. It is more of a pleasant outing than a dare.",
            "mild_failure": "The sheet wraps your face halfway down. You complete the run by feel and by shouting.",
            "failure": "A gust catches the sail and you drift sideways into the sweet pea frames. The sweet peas do not forgive you.",
            "critical_failure": "The sail whips off, lands on a cold frame and the bath carries on without you. You have to walk down, in front of everyone.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+S", "social": "+S"},
        },
        {
            "label": "Time it for Norman instead",
            "description": "Be the stopwatch person.",
            "critical_success": "Norman rides like a champion and you call every step perfectly. He gives you the stopwatch and a fierce, damp hug.",
            "success": "Norman does a fine run on your timing. He buys the tea and tells everyone you are the real talent.",
            "mild_success": "Norman gets down alive and slightly offended at the time. You say it was a very good time. It was not.",
            "mild_failure": "You press the button late and Norman is told he was slower than a snail. He takes this badly for twenty minutes.",
            "failure": "You drop the stopwatch down the steps. It is later found in the bath, still going, with a worse time than Norman's.",
            "critical_failure": "You are so busy timing that you miss the bath coming back up the steps on a rope Norman forgot to untie. It misses you narrowly and flattens the thermos table.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Take a flask and cheer",
            "description": "Somebody has to hold the biscuits.",
            "critical_success": "You cheer so loudly that three people join the next run and the whole allotment ends up in a conga line. You are given the last custard cream.",
            "success": "You pass round tea and shout encouragement. The mood is lovely and the biscuits are excellent.",
            "mild_success": "A quiet morning in the sun, a few good laughs and half a flapjack. Nothing is damaged.",
            "mild_failure": "The tea goes cold and so does the conversation. You leave before the second run.",
            "failure": "You cheer at the wrong moment and put a rider off. The bath shoots off sideways and you get the blame, and the flask is cracked.",
            "critical_failure": "Your cheer sets off a nearby cockerel, which sets off the dog, which sets off the whole allotment. Everyone goes home early and very cross.",
            "checks": {"social": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
