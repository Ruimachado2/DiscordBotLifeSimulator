# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   march_the_sea [appliance_march/march_the_sea.py]: any option except tell_them_that_they_needn_t_come_back (in 2 to 4 days); tell_them_that_they_needn_t_come_back on a loss (in 2 to 4 days)
# --- End of story links ---

# Appliances, epilogue after they come home: the kitchen's back, with
# new rules.

EVENT = {
    "id": "march_good_morning",
    "title": "Good Morning",
    "description": "The fridge is back in its square. The kettle's back on its base. There's sand in the salad drawer and you're not to touch it.\n\nThere's a new notice in magnetic letters. 'PLES SAY IT.' Under it is a descaling rota, and the only name on it is yours.\n\nThey're all looking at you.",
    "followup_only": True,
    "after": [
        {
            "event": "march_the_sea",
            "option": "sit_down_in_the_sand_with_them",
            "in_days": [
                2,
                4,
            ],
        },
        {
            "event": "march_the_sea",
            "option": "hold_them_to_the_treaty",
            "in_days": [
                2,
                4,
            ],
        },
        {
            "event": "march_the_sea",
            "option": "ask_those_with_rust_to_stay_out_of_the_spray",
            "in_days": [
                2,
                4,
            ],
        },
        {
            "event": "march_the_sea",
            "option": "say_sorry_now_that_you_re_here",
            "in_days": [2, 4],
        },
        {
            "event": "march_the_sea",
            "option": "paddle",
            "in_days": [
                2,
                4,
            ],
        },
        {
            "event": "march_the_sea",
            "option": "tell_them_that_they_needn_t_come_back",
            "outcome": "loss",
            "in_days": [
                2,
                4,
            ],
        },
    ],
    "options": [
        {
            "label": "'Good morning, everyone'",
            "description": "You feel daft. You say it anyway.",
            "conduct": "kind",
            "critical_success": "You say it, and they say it back, all of them, in one hum. The neighbours think it's a train. It's the nicest thing that's ever been said to you before eight.",
            "success": "You say it, and mean it, and every light in the kitchen comes on, including two that you'd thought were broken.",
            "mild_success": "You say it. There's a small click from the kettle.",
            "mild_failure": "You forget the freezer. It's a cold sort of day.",
            "failure": "You say it with a yawn in the middle. The toaster gives you a look and does one side.",
            "critical_failure": "You say it to the wrong wall. The boiler's in the other room. The boiler heard.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Stick to the descaling rota",
            "description": "It's your turn. It's always your turn.",
            "critical_success": "It all runs so well that the electric company sends somebody round to look at the meter. He leaves with a cup of tea and tears in his eyes.",
            "success": "The kettle boils in half the time, and whistles something from the march.",
            "mild_success": "You're down on your knees with a brush by nine. It's rather peaceful.",
            "mild_failure": "You're a week behind already. There's a tut from under the sink.",
            "failure": "You use the wrong bottle. The kettle's got hiccups.",
            "critical_failure": "You descale the hairdryer. It hadn't got any. It has now.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Hang up a bigger picture of the sea",
            "description": "Opposite the fridge.",
            "critical_success": "You hang it, and stand back. There's a small shape in the corner that you hadn't noticed in the shop. It's a fridge, on a dune, and somebody sitting next to it.",
            "success": "At night, when you come down for a glass of water, the fridge has got its door open so that the light's on it.",
            "mild_success": "It's a bit too blue, but they like it.",
            "mild_failure": "You've hung it upside down. The fridge doesn't like to say.",
            "failure": "It's a picture of Skegness, not their sea. They can tell.",
            "critical_failure": "It's a very good picture. By Wednesday, they've all got their coats on again.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "-S",
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Give them all Sunday off",
            "description": "It's cold beans, then.",
            "critical_success": "Word gets about. By the next Sunday there isn't a machine running in the whole street, and you can hear birds, and people talking over fences.",
            "success": "You all just sit there in the sun, ticking a bit as you cool. You look forward to it all week.",
            "mild_success": "It's quiet. You read a whole book.",
            "mild_failure": "You eat beans from the tin with a fork, looking at the clock. The clock's stopped. It's Sunday.",
            "failure": "You last until eleven, and make a piece of toast. The silence is awful.",
            "critical_failure": "The smoke alarm takes its day off too. That's how you find out about the beans.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
        },
    ],
}
