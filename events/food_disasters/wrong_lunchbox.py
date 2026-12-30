# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_wrong_lunchbox [food_disasters/after_food_wrong_lunchbox.py]: hunt_down_the_owner on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Wrong Lunchbox

EVENT = {
    "id": "food_wrong_lunchbox",
    "conditions": {"flags": ["has_job"]},
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Wrong Lunchbox",
    "description": (
        "At lunch you open your lunchbox and find a tub of something "
        "that is definitely not yours. It is neatly layered, labelled "
        "'Thursday', and smells of ambition.\n\n"
        "Somewhere across the building, a stranger is opening your cheese sandwich."
    ),
    "options": [
        {
            "label": "Eat it anyway",
            "description": "Lunch is lunch.",
            "critical_success": "It is the best meal you have ever had. You find out who made it and they offer to swap lunches every week.",
            "success": "It is a lovely lasagne. You feel like a thief and a winner at once.",
            "mild_success": "It is fine. A bit healthy. You finish it out of politeness.",
            "mild_failure": "It is mostly quinoa and a small sad radish. You are hungry again by three.",
            "failure": "It is full of coriander, which tastes of soap to you. You eat half and regret all of it.",
            "critical_failure": "It is a very hot curry from a very serious cook. You spend the afternoon in a haze of tears and hiccups.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Hunt down the owner",
            "description": "Swap back, with dignity.",
            "critical_success": "The owner turns out to be delightful. You swap lunches and end up with a standing lunch date.",
            "success": "You find them, swap boxes and laugh about it. Both of you will remember this fondly.",
            "mild_success": "You find them, but they have already eaten your sandwich. You get a biscuit as an apology.",
            "mild_failure": "You wander three floors and meet eight people who look guilty about something unrelated.",
            "failure": "You accuse the wrong person of theft. It is a very long afternoon.",
            "critical_failure": "You announce the mix-up over the office speaker. It turns out to be the director's lunch.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "food_air_fryer_evangelist"}]},
                    "success": "It's the air fryer evangelist, who is thrilled anyone came looking. You swap boxes and escape with only one grape.",
                    "failure": "You accuse the air fryer evangelist. They are innocent and wounded, and bring you eggs for a week.",
                },
            ],
        },
        {
            "label": "Leave a note and starve nobly",
            "description": "Honour over hunger.",
            "critical_success": "The owner leaves you a thank-you note and a cake. Honour has a delicious flavour.",
            "success": "You get your own lunch back by teatime, a bit squashed but intact.",
            "mild_success": "Your honour is intact. Your stomach is not. A kind colleague shares a crisp.",
            "mild_failure": "You wait all afternoon. Nobody answers the note.",
            "failure": "You are so hungry you start eating the paper napkin that came with it.",
            "critical_failure": "The note is found by the wrong person, who thinks it is a love letter and replies at length.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Buy a meal deal and forget it",
            "description": "Money solves lunch.",
            "critical_success": "The meal deal is on offer, the shop has your favourite sandwich and you feel quietly rich.",
            "success": "A reasonable sandwich, a decent crisp, no regrets.",
            "mild_success": "The sandwich is limp but the drink is cold. You call it a draw.",
            "mild_failure": "The shop has run out of everything but egg and cress.",
            "failure": "You pay full price for a sandwich that falls apart in your lap.",
            "critical_failure": "You buy a meal deal, drop it in the lift and the lift keeps it.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
