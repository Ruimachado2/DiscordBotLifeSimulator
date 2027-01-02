# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_seagull_mugging [pets_and_animals/seagull_mugging.py]: hire_the_gulls on a big win (in 5 to 14 days)
# --- End of story links ---

# The gulls you hired to guard the house catch somebody.

EVENT = {
    "id": "pet_gulls_on_guard",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "pet_seagull_mugging",
        "option": "hire_the_gulls",
        "outcome": "big_win",
        "in_days": [5, 14],
    },
    "title": "The Night Watch Has Something",
    "description": "The big gull with the scar is on your doorstep. You have been paying in chips, as agreed, and tonight the guards have earned them: they are sitting on somebody in your front garden.\n\nHe says he only came to read the meter. He is holding your gnome.",
    "options": [
        {
            "label": "Hear the man out",
            "description": "Forty gulls are waiting for your verdict.",
            "critical_success": "He confesses to every gnome in the postcode. You're given a reward and the gulls get a whole fish supper.",
            "success": "He puts the gnome back, apologises to the gulls and leaves at speed.",
            "mild_success": "He really was reading the meter. The gnome was just nice. Everyone is a bit embarrassed.",
            "mild_failure": "He talks for so long that the gulls get bored and eat his sandwiches, then look at you about the bill.",
            "failure": "The gulls see you waiting, think you are weak and sit on you as well.",
            "critical_failure": "He is from the council, and now there is a file on you with 'gulls' written on it twice.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give the gulls a pay rise",
            "description": "Good staff are hard to find.",
            "critical_success": "They are so touched that they bring you a ring they found. It's a very good ring.",
            "success": "A second portion each. Morale on the roof has never been higher.",
            "mild_success": "They accept, and then ask about holidays.",
            "mild_failure": "They want vinegar. You did not budget for vinegar.",
            "failure": "Word gets to the pier. Sixty more gulls apply for jobs.",
            "critical_failure": "The talks about pay turn into a strike. They make a mess on your best coat, forty times.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "money": "-S"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Let them all go",
            "description": "It's been lovely. It's also been very loud.",
            "critical_success": "A proud goodbye. The scarred one leaves you a single chip, cold, and it means a lot.",
            "success": "They take their last chips and go back to the sea without fuss.",
            "mild_success": "They go, mostly. One stays on the chimney to give advice.",
            "mild_failure": "They leave slowly, over every parked car on the street.",
            "failure": "They do not accept that their job is over and protest round your bins.",
            "critical_failure": "They go back to stealing people's food, starting with you.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
        },
    ],
}
