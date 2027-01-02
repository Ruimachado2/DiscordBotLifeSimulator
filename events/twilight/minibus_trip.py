# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_reunion_slides [twilight/reunion_slides.py]: plan_the_next_trip on a win (in 5 to 12 days)
# --- End of story links ---

# The trip planned at the slide show actually happens.

EVENT = {
    "id": "twilight_minibus_trip",
    "stages": ["senior"],
    "once": True,
    "after": {
        "event": "twilight_reunion_slides",
        "option": "plan_the_next_trip",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "title": "The Minibus",
    "description": "The date you set at the slide show has arrived, and so has the minibus. It has one working door. The over-seventies are on board with flasks, including several who only came last time to look unimpressed. Someone has to decide where it goes.",
    "options": [
        {
            "label": "To the sea, all of it",
            "description": "No stopping.",
            "critical_success": "The sea is flat, blue and perfect. A woman who has not smiled since 1994 paddles up to her knees. You did that.",
            "success": "Chips, gulls and a long sit on a bench. Everyone agrees to do it again.",
            "mild_success": "You reach the sea at dusk and see roughly half of it.",
            "mild_failure": "The minibus reaches a car park near the sea and refuses to go further.",
            "failure": "You end up at a furniture warehouse called The Sea.",
            "critical_failure": "All of it means all of it. The minibus carries on past the sand, past the paddlers and out beyond the last buoy, with you at the wheel insisting it's nearly there.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+XS"},
            "deadly": "Drove a minibus into the sea",
        },
        {
            "label": "A mystery tour",
            "description": "Even the driver doesn't know.",
            "critical_success": "You find a village that serves the best cream tea in the land and is not on any map. You tell no one.",
            "success": "Three garden centres and a castle. A triumph.",
            "mild_success": "Mostly roundabouts, but lovely ones.",
            "mild_failure": "The mystery is where the toilets are.",
            "failure": "You arrive, after three hours, back at the village hall.",
            "critical_failure": "You cross a border by mistake with one passport between fourteen.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Lead a singalong",
            "description": "Every verse.",
            "critical_success": "The whole bus sings in four parts. The driver weeps and won't take any money.",
            "success": "A very good singalong. Nobody notices the journey.",
            "mild_success": "One song, twelve times.",
            "mild_failure": "Two groups sing two different songs, loudly, for an hour.",
            "failure": "The driver puts you off at a lay-by until you stop.",
            "critical_failure": "A high note shatters the working door's window.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Sit by the one working door with your flask",
            "description": "Someone sensible should.",
            "critical_success": "You get the best view, first off at every stop, and the last slice of cake.",
            "success": "A peaceful ride with a good cup of tea.",
            "mild_success": "A cold, windy ride, but the tea is still good.",
            "mild_failure": "You're shut in the door twice.",
            "failure": "Your flask empties itself into your lap on a bend.",
            "critical_failure": "The door opens on a hill and your sandwiches leave for good.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
