# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_replacement_horse [travel_mishaps/replacement_horse.py]: organise_a_horse_queue on a win (in 2 to 8 days)
# May book:
#   then_travel_replacement_horse [travel_mishaps/then_travel_replacement_horse.py]: hand_it_to_the_man_in_the_suit on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows travel_replacement_horse, when "organise_a_horse_queue" went well.

EVENT = {
    "id": "after_travel_replacement_horse",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_replacement_horse",
        "option": "organise_a_horse_queue",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Horse Queue Lives On",
    "description": "**The horse queue you organised actually worked**, and the commuters haven't forgotten. A man from the railway wants you to run it again, properly, with a rosette.",
    "options": [
        {
            "label": "Take the rosette",
            "description": "Somebody has to keep the list of turns.",
            "critical_success": "Your list of turns works so well that the railway pays you a bonus and names a bench after the horse and you.",
            "success": "Everyone gets a turn and someone brings flapjacks.",
            "mild_success": "It runs nicely until the school run.",
            "mild_failure": "You lose the list of turns down a drain.",
            "failure": "The horse follows its own timetable.",
            "critical_failure": "The rosette is eaten, then the list of turns, then your sandwich.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Give the horse a day off",
            "description": "It's been carrying everyone.",
            "critical_success": "The horse rests its head on your shoulder, and everyone on the platform says 'aww'.",
            "success": "A happy horse, a bag of carrots and a nice walk.",
            "mild_success": "The horse is grateful. The commuters less so.",
            "mild_failure": "It takes the day off next to the ticket machine.",
            "failure": "Forty people look at you instead.",
            "critical_failure": "They decide you're the replacement service.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "conduct": "kind",
        },
        {
            "label": "Hand it to the man in the suit",
            "description": "Let him have a go.",
            "critical_success": "He turns out to be brilliant and sends you a hamper for trusting him.",
            "success": "He takes it on with pride. You're free.",
            "mild_success": "He does fine, mostly for himself.",
            "mild_failure": "He rings you every ten minutes.",
            "failure": "He sells places in the queue.",
            "critical_failure": "He declares himself Station King and bans you from the platform.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
