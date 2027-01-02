# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_last_voyage [twilight/last_voyage.py]: sail_around_the_islands, climb_the_big_hill on a win (in 4 to 10 days)
# May book:
#   twilight_minibus_trip [twilight/minibus_trip.py]: plan_the_next_trip on a win (in 5 to 12 days)
# --- End of story links ---

# A while after the over-seventies adventure: the club wants the holiday slides.

EVENT = {
    "id": "twilight_reunion_slides",
    "stages": ["senior"],
    "once": True,
    "after": [
        {
            "event": "twilight_last_voyage",
            "option": "sail_around_the_islands",
            "outcome": "win",
            "in_days": [4, 10],
        },
        {
            "event": "twilight_last_voyage",
            "option": "climb_the_big_hill",
            "outcome": "win",
            "in_days": [4, 10],
        },
    ],
    "title": "The Slide Show",
    "description": "The over-seventies club has booked the hall, the projector and a tea urn. They want to relive The Adventure. The half who stayed at home have also come, with folded arms.",
    "options": [
        {
            "label": "Narrate the whole thing",
            "description": "With sound effects.",
            "critical_success": "You do the wind, the seagulls and the man with the sandwiches. By the end the stay-at-homes are signing up for next year.",
            "success": "A lovely evening. Someone says it's better than being there, which, for them, it is.",
            "mild_success": "You lose two slides and fill in with a long story about socks.",
            "mild_failure": "The projector eats slide nine. It was the good one.",
            "failure": "Every slide is your thumb. You narrate your thumb.",
            "critical_failure": "The projector catches fire and takes the only copy. The urn survives.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+L"},
        },
        {
            "label": "Exaggerate, a lot",
            "description": "Every adventure is better with a sea monster in it.",
            "critical_success": "The sea monster gets a standing ovation. The local paper prints it as fact.",
            "success": "They believe most of it. Maureen wants to know when the sea monster is open to visitors.",
            "mild_success": "They let you off, mainly because of the biscuits.",
            "mild_failure": "A fellow traveller corrects you, gently, then less gently.",
            "failure": "Someone has their own photos. The sea monster is a carrier bag.",
            "critical_failure": "You're asked to lead a trip back to the sea monster. They've paid deposits.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Plan the next trip",
            "description": "Why stop now?",
            "critical_success": "Twenty names on the sheet before the tea's poured. You're elected Captain for life and given a hat.",
            "success": "A date is set and a minibus promised. You feel about twelve.",
            "mild_success": "You get three names, one of them a dog.",
            "mild_failure": "They vote for the garden centre.",
            "failure": "An argument about sandwiches ends the meeting.",
            "critical_failure": "You're made treasurer, and the deposits are in your name.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
        },
        {
            "label": "Do the washing up",
            "description": "Let the others have the glory.",
            "critical_success": "The urn has never shone like it. Jean slips you the last of the good biscuits and a long, happy chat.",
            "success": "A warm, soapy, happy evening, hearing your own adventure through the kitchen hatch.",
            "mild_success": "You miss the best bit, which was about you.",
            "mild_failure": "You drop a saucer during the quiet slide.",
            "failure": "They tell your part and give it to Alan.",
            "critical_failure": "You flood the hall kitchen. The adventure continues.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
