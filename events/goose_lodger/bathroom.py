# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_goose_lodger_bathroom [goose_lodger/after_goose_lodger_bathroom.py]: bang_on_the_door on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The goose lodger takes over the bathroom.

EVENT = {
    "id": "goose_lodger_bathroom",
    "title": "Occupied",
    "weight": 4,
    "conditions": {"flags": ["goose_lodger"]},
    "description": "The goose has been in the bath for three hours. It has used all the hot water, all your bubble bath and your towel. Through the door comes a relaxed honk.",
    "options": [
        {
            "label": "Bang on the door",
            "description": "It's your bathroom.",
            "critical_success": "The goose is so startled that it cleans the whole bathroom to say sorry. It's never looked better.",
            "success": "The goose climbs out, wraps itself in your towel and leaves you the last of the warm water.",
            "mild_success": "It comes out eventually. The floor is a lake, but the room is yours.",
            "mild_failure": "It honks 'five more minutes'. It means another hour.",
            "failure": "The goose turns the tap on harder. Water comes through the ceiling below.",
            "critical_failure": "The door opens, the goose chases you all the way down the stairs, on your back for most of them, and then goes back to its bath.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Wait politely",
            "description": "It has to come out some time.",
            "critical_success": "It comes out so pleased with your manners that it leaves you a coin it found down the plughole.",
            "success": "It comes out after a while and there's still a bit of warm water. A win.",
            "mild_success": "You wash at the kitchen sink. It's fine. It's probably good for you.",
            "mild_failure": "You wait until bedtime and go to bed unwashed.",
            "failure": "You wait so long that people start to comment on the smell. Yours.",
            "critical_failure": "You fall asleep outside the door. The goose steps on your face on the way out.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
            "money_gained": {"critical_success": 1},
        },
        {
            "label": "Let the bath go cold on it",
            "description": "Turn off the hot water at the tank.",
            "critical_success": "The goose hates it so much that it packs its bag and leaves for somewhere with better plumbing.",
            "success": "Cold bath, cross goose, short visit. It stays out of the bathroom all week.",
            "mild_success": "It grumbles, gets out and gives you a long look.",
            "mild_failure": "The goose likes cold water. It's a goose. It stays in even longer.",
            "failure": "You turn off the wrong tap and flood the hall.",
            "critical_failure": "The goose works out what you did and hides your left shoes. All of them.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-XS", "failure": "-S"},
            "effects": {"happiness": "+M"},
            "critical_success_sets": {"flags": ["-goose_lodger"]},
            "failure_effects": {"stress": 20},
        },
    ],
}
