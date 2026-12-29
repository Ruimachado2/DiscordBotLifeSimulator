# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   dare_swan_remembers [daredevils/swan_remembers.py]: distract_gerald_with_bread on extreme failure or high failure or mild failure or mild success or high success (in 4 to 12 days); wade_out_and_touch_the_nest (in 4 to 12 days)
# --- End of story links ---

# A dare to touch the swan's nest on the river island.

EVENT = {
    "id": "dare_swan_egg",
    "title": "Touch the Swan's Nest",
    "description": (
        "The dare is simple: wade out to the little island on the river and touch the swan's "
        "nest. Everyone knows the swan. Its name is Gerald. Gerald once broke a canoe in half. "
        "Gerald is watching {name} from the island right now, very still.\n\n"
        "Somebody whispers: 'He's bigger than last year.'"
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Wade out and touch the nest",
            "description": "Quickly. Quietly. Gerald might be napping.",
            "critical_success": "You touch the nest and wade back before Gerald notices. You're a legend for years, and one fluffy cygnet follows you home.",
            "success": "You touch it! Gerald chases you back across the river, but you're faster.",
            "mild_success": "You touch it, and Gerald gives you one hard peck on the way back. Worth it.",
            "mild_failure": "Gerald meets you halfway. You retreat with a swan-shaped bruise.",
            "failure": "Gerald attacks. It's not a fight, it's a lesson.",
            "critical_failure": "Gerald was not napping.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Picked a fight with a swan called Gerald and lost on points",
            "sets": {"personality": {"daring": "+1"}},
            "critical_success_sets": {"pets": "+1"},
        },
        {
            "label": "Distract Gerald with bread",
            "description": "Bread is a universal language.",
            "critical_success": "Gerald eats the bread, then lets you pat him. Now he's your friend and follows you everywhere.",
            "success": "Gerald goes for the bread and you dash to the nest and back. Clever.",
            "mild_success": "Gerald takes the bread and gives you a long, cold stare. You touch the nest anyway.",
            "mild_failure": "Gerald takes the bread and then takes a bite out of you.",
            "failure": "Gerald takes the bread, the bag and your trainer.",
            "critical_failure": "Gerald doesn't like that kind of bread.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Offered a swan the wrong kind of bread",
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Dare someone else instead",
            "description": "Pass the dare on. That's allowed, right?",
            "critical_success": "You pass the dare to the biggest show-off there, who runs off screaming from Gerald. Best day ever.",
            "success": "Someone else takes it. You watch from a safe distance, eating crisps.",
            "mild_success": "Nobody takes it, but nobody makes you either.",
            "mild_failure": "Everyone calls you chicken. Gerald seems to agree.",
            "failure": "They throw you in the river as a forfeit.",
            "critical_failure": "They throw you in right next to the island.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Admire Gerald from the bank",
            "description": "He's a beautiful bird. Really.",
            "critical_success": "Gerald glides over and bows. Everyone's speechless. You've been chosen.",
            "success": "You sit on the bank and watch the river go by. Peaceful, actually.",
            "mild_success": "A quiet afternoon. Your mates get bored and leave you to it.",
            "mild_failure": "Your mates think you're scared. You are, a bit.",
            "failure": "Gerald comes over to see what you're looking at.",
            "critical_failure": "Gerald takes your sandwich. He's watching you now. Always.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
    ],
}
