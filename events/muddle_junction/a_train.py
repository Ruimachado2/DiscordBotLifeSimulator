# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   junction_a_train [muddle_junction/a_train.py]: any option except let_it_go on a loss (in 2 days); let_it_go (in 3 days)
# May book:
#   junction_a_train [muddle_junction/a_train.py]: any option except let_it_go on a loss (in 2 days); let_it_go (in 3 days), if its conditions hold
# --- End of story links ---

# The way out: a train does come, after a few days.

EVENT = {
    "id": "junction_a_train",
    "title": "A Train",
    "place": "muddle_junction",
    "weight": 8,
    "conditions": {"days_away": {"min": 3}},
    "description": "There's a light on the line. Nobody dares say it. The rails begin to sing, and then it's there: a real train, with real doors, and they're open.\n\nMost of the platform doesn't move. They look at the tents and the beans and one another. 'It'll only be a short stop,' says the woman with the rosette.",
    "options": [
        {
            "label": "Get on",
            "description": "It's what you came for.",
            "critical_success": "You have a window seat, a table and a man with a trolley. Four hundred people wave you off with one enormous handkerchief.",
            "success": "The doors close behind you, and Muddle Junction slides away into the dusk. You're home for supper.",
            "mild_success": "You stand all the way, next to the cellist, but it's the way home.",
            "mild_failure": "It's the sort of door you have to press a button for. You find the button as it leaves.",
            "failure": "The short stop is very short.",
            "critical_failure": "You're on! It goes to the end of the platform, thinks better of it and comes back.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["left_muddle_junction"]},
            "failure_followup": {"event": "junction_a_train", "in_days": 2},
        },
        {
            "label": "Hold the door for the others",
            "description": "They've been waiting longer than you.",
            "critical_success": "The dentist man goes first, then everyone who wants to. You're the last aboard, and they've kept you the best seat all the way home.",
            "success": "Eleven of them come with you. The rest hand up sandwiches. You're all home by ten.",
            "mild_success": "Nobody else wants to, in the end, but they thank you, and you jump on. Home.",
            "mild_failure": "They're so polite about who goes first that the train gives up.",
            "failure": "Your foot's in the door, and then it isn't, and then it's a different train.",
            "critical_failure": "The guard blows his whistle at you. It's been years since he's used it, and he can't stop.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["left_muddle_junction"]},
            "failure_followup": {"event": "junction_a_train", "in_days": 2},
        },
        {
            "label": "Commandeer it as a minister",
            "description": "You've a cushion. You outrank a guard.",
            "critical_success": "The driver salutes the cushion and asks where to. You're dropped at the end of your own road, though there's no line there.",
            "success": "The guard checks the cushion against a list, and it's on the list. It's straight home, no stops.",
            "mild_success": "He'll allow it, if he can have the stool. You ride home in state, standing.",
            "mild_failure": "It's a different government on board, and they don't recognise yours.",
            "failure": "You leave office the moment you leave the platform. You have to get off to be in charge of getting on.",
            "critical_failure": "There's a coup while your back's turned. You're wanted in the waiting room.",
            "conditions": {"flags": ["junction_minister"]},
            "difficulty": "easy",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"place": "home", "flags": ["left_muddle_junction"]},
            "failure_followup": {"event": "junction_a_train", "in_days": 2},
        },
        {
            "label": "Let it go",
            "description": "The beans are nearly ready.",
            "critical_success": "The platform cheers till the lamps shake. There's a feast, and the beans are superb.",
            "success": "It pulls out with a sigh, and so do you. It's a lovely evening on the platform.",
            "mild_success": "You wave. You feel all right about it by bedtime.",
            "mild_failure": "You remember you left the oven on.",
            "failure": "They were rather hoping for your bench.",
            "critical_failure": "The guard throws your post out as he goes by. It's all bills.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "junction_a_train", "in_days": 3},
            "failure_followup": {"event": "junction_a_train", "in_days": 3},
        },
    ],
}
