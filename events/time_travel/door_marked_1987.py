# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_door_marked_1987 [time_travel/after_time_door_marked_1987.py]: report_it_to_the_landlord on a loss (in 2 to 8 days)
#   after_time_door_marked_1987_well [time_travel/after_time_door_marked_1987_well.py]: report_it_to_the_landlord on a win (in 2 to 8 days)
# --- End of story links ---

# The way into 1987 (events/year_1987/): time stands still at home, and
# what the character does there is remembered when they get back.

EVENT = {
    "id": "time_door_marked_1987",
    "title": "The Other Door at the Dog and Duck",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 1.5,
    "description": "There are three doors by the loos at the Dog and Duck. One says LADIES, one says GENTS and the third has a brass plate that says 1987.\n\nIt wasn't there last week. Behind it, somebody is playing a synthesiser with one finger.",
    "options": [
        {
            "label": "Walk straight in",
            "description": "It's probably a theme night.",
            "critical_success": "You stride through like a regular. The whole pub cheers, thinking you're somebody else. The door clicks shut and turns into a cupboard.",
            "success": "You step through into a wall of hairspray. It isn't a theme night. When you turn round, the door is a cupboard.",
            "mild_success": "You go in for a quick look. The quick look is now 1987, and the door is a cupboard.",
            "mild_failure": "You catch your sleeve on the handle and fall into 1987 backwards. The door becomes a cupboard out of tact.",
            "failure": "You walk in, walk out again and find it's still 1987. You've used the wrong side.",
            "critical_failure": "You trip over the step and land in a stranger's prawn cocktail, about thirty years before you meant to. The door has gone.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"place": "year_1987"},
            "failure_sets": {"place": "year_1987"},
        },
        {
            "label": "Prop it open with a bar stool",
            "description": "A sensible time traveller plans ahead.",
            "critical_success": "The stool holds. You enjoy ten minutes of 1987, buy a chocolate bar from when they were big and stroll home again.",
            "success": "The stool holds long enough for a good look round and a free badge. You're back before your drink is warm.",
            "mild_success": "The stool wobbles. You see one shoulder pad and come straight back.",
            "mild_failure": "The stool is from 1987 too, and would like to go home. It takes you with it.",
            "failure": "Somebody in 1987 needs a stool. The door swings shut behind you.",
            "critical_failure": "The stool folds, the door slams and you're in 1987 holding one wooden leg.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"place": "year_1987"},
        },
        {
            "label": "Report it to the landlord",
            "description": "It's his wall.",
            "critical_success": "He looks at it, sighs and hangs an OUT OF ORDER sign on 1987. Your drink is on the house.",
            "success": "'Not again,' he says, and moves the fruit machine in front of it. He buys you a packet of nuts.",
            "mild_success": "He says it comes and goes. He doesn't say what else does.",
            "mild_failure": "He says he can't see a door. He says it a bit too quickly.",
            "failure": "He thinks you're complaining about the loos, and is hurt.",
            "critical_failure": "He asks when you last had some water, in front of everyone.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Use the door you came for",
            "description": "First things first.",
            "critical_success": "You did the important thing first. When you come out, the third door has gone and there's a pound coin where it stood.",
            "success": "You wash your hands and don't look at it. It leaves, a little offended.",
            "mild_success": "You hear one bar of a very catchy tune, and hum it for a week.",
            "mild_failure": "You hum the tune out loud. It hasn't been out of fashion long enough.",
            "failure": "You spend the evening wondering, which is worse than going.",
            "critical_failure": "You pick the wrong door in a hurry. It isn't 1987. It isn't yours either.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": 1},
        },
    ],
}
