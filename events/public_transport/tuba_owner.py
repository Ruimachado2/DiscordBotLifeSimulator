# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_seat_fourteen [public_transport/seat_fourteen.py]: take_it_home_for_safekeeping on a win (in 2 days)
# May book:
#   bus_bandstand_tuba [public_transport/bandstand_tuba.py]: ask_for_a_lesson_first on a big win (in 5 to 12 days)
# --- End of story links ---

# The Tuba Man Calls

EVENT = {
    "id": "bus_tuba_owner",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Tuba Man Calls",
    "description": "There is a knock at the door. A small round man with enormous lungs says he has been following the trail of a tuba from the number 14.\n\nHe is holding a photograph of it as a baby tuba, which is just a cornet.",
    "after": {
        "event": "bus_seat_fourteen",
        "option": "take_it_home_for_safekeeping",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Hand it straight back",
            "description": "A happy reunion.",
            "critical_success": "He weeps, hugs the tuba, then hugs you, and insists you take the envelope he brought.",
            "success": "He is delighted and presses a reward into your hand.",
            "mild_success": "He thanks you warmly, though he checks it over for scratches first.",
            "mild_failure": "He finds a thumbprint and goes very quiet. He takes the tuba without a word.",
            "failure": "He says it sounds different now and asks what you've been playing to it.",
            "critical_failure": "He says this is not his tuba. You now have to work out whose it is, and he has eaten all your biscuits.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
            },
            "money_gained": {
                "success": "+S",
                "critical_success": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Ask for a lesson first",
            "description": "You've grown attached.",
            "critical_success": "He teaches you all afternoon and declares you a natural. You're invited to play at the bandstand.",
            "success": "You learn most of a tune. He says it's the best he's heard from a beginner in a hallway.",
            "mild_success": "You learn one note and use it with great confidence.",
            "mild_failure": "He spends an hour on how to hold it, then has to catch his bus.",
            "failure": "You go purple and see stars. He takes the tuba gently away.",
            "critical_failure": "Your lesson is so loud that a window cracks. He has gone before you can discuss who's mending it.",
            "checks": {
                "intelligence": 1,
                "health": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
                "social": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Pretend you've never seen a tuba",
            "conduct": "shifty",
            "description": "Deny everything.",
            "critical_success": "He believes you so completely that he apologises and buys you a bun. The tuba is yours.",
            "success": "He leaves, puzzled. The tuba stays quiet in the hall, as if it's on your side.",
            "mild_success": "He leaves, but he writes down your door number.",
            "mild_failure": "The tuba slides over in the hall with an enormous clang. You give it back, red-faced.",
            "failure": "He points at the tuba behind you. There follows a long silence, after which he takes it.",
            "critical_failure": "He tells the whole bus route. Passengers now clutch their bags when you get on.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-M",
                "stress": 15,
            },
            "critical_failure_sets": {
                "rep": {
                    "neighbours": "-1",
                },
            },
        },
    ],
}
