# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_face_painting [village_fete/face_painting.py]: paint_him_a_magnificent_tiger on a win (in 2 to 6 days)
# May book:
#   fete_tiger_meeting [village_fete/tiger_meeting.py]: give_him_fresh_stripes on a big win (in 3 to 8 days)
# --- End of story links ---

# Follows painting the serious man a tiger.

EVENT = {
    "id": "fete_tiger_touch_up",
    "stages": ["teen", "young_adult", "adult"],
    "after": {
        "event": "fete_face_painting",
        "option": "paint_him_a_magnificent_tiger",
        "outcome": "win",
        "in_days": [2, 6],
    },
    "once": True,
    "title": "The Tiger Wants a Touch-Up",
    "description": "The very serious man from the face painting stall has found your house. He hasn't washed his face. He says the tiger has been going down well at meetings, but the stripes are fading.",
    "options": [
        {
            "label": "Give him fresh stripes",
            "description": "With the kitchen paints.",
            "critical_success": "Better than the first. He roars at the window and insists on paying much more than it's worth.",
            "success": "Neat new stripes. He pays for your trouble and walks off happy.",
            "mild_success": "He leaves more leopard than tiger, but he pays something.",
            "mild_failure": "The stripes go the wrong way and he notices at once.",
            "failure": "You use beetroot. He is now a pink tiger with an appointment.",
            "critical_failure": "It's permanent marker. He'll be a tiger until the summer.",
            "effects": {"money": "+S", "happiness": "+S"},
            "checks": {"intelligence": 1, "stress": -1},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Talk him into a wash",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_chair_dries_out",
                                "option": "offer_to_take_your_turn_in_the_stocks",
                                # On a natural 20 every sponge misses.
                                "outcome": ["loss", "mild_success", "success"],
                            }
                        ]
                    },
                    "success": "You tell him you got much wetter in the stocks. He washes and admits it was time.",
                    "failure": "You bring the stocks sponge, out of habit. He growls at it.",
                },
            ],
            "description": "Gently.",
            "critical_success": "He cries the whole tiger off and says nobody has ever understood him so well. You've made a friend for an afternoon.",
            "success": "He washes, looks in the mirror and admits it was time.",
            "mild_success": "He washes one half.",
            "mild_failure": "He says the meetings won't respect him.",
            "failure": "He growls at the face cloth.",
            "critical_failure": "He bolts round the garden and you chase him with a sponge in front of the whole road.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hand him the paints and let him learn",
            "description": "Teach him to do it himself.",
            "critical_success": "He turns out to have a real gift and paints you a splendid badger in return.",
            "success": "He manages three good stripes and is immensely proud.",
            "mild_success": "He manages one and a smudge.",
            "mild_failure": "He paints his glasses.",
            "failure": "He gets it in the carpet.",
            "critical_failure": "He paints you, while you're trying to stop him.",
            "effects": {"happiness": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
