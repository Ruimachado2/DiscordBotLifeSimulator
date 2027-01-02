# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_pigeon_post [pets_and_animals/pigeon_post.py]: write_back on mild success or high success (in 5 to 14 days)
# --- End of story links ---

# Follows a friendly reply to the pigeon's letters.

EVENT = {
    "id": "pet_pigeon_spoons",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "About the Spoons",
    "after": {
        "event": "pet_pigeon_post",
        "option": "write_back",
        "outcome": ["success", "mild_success"],
        "in_days": [5, 14],
    },
    "description": "The pigeon is back on the window ledge. 'Dear friend,' says the tiny letter, from the person you have been writing to. 'It is time you knew about the spoons. Bench by the bandstand, noon. Come with a clean teaspoon so that I know it's you.'",
    "options": [
        {
            "label": "Take your cleanest teaspoon",
            "description": "Polish it first.",
            "critical_success": "A very old woman checks the spoon, cries with joy and makes you a Keeper. It comes with a badge and a fat envelope of money.",
            "success": "Your letter friend is delightful. You are made a Keeper of the Spoons, which mostly means lunch once a month.",
            "mild_success": "You have a lovely chat and are made a sort of Keeper, though the explanation is drowned out by an ice-cream van.",
            "mild_failure": "There is a smear on your spoon. The meeting is polite but short.",
            "failure": "You bring a dessert spoon. Everyone gasps and they all leave the bench.",
            "critical_failure": "Every spoon in your pocket is confiscated, then your house keys, which jingled suspiciously.",
            "money_lost": {"critical_failure": "-XS"},
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M", "money": "+S"},
            "sets": {"flags": ["spoon_keeper"]},
        },
        {
            "label": "Watch from behind a bush",
            "description": "See who turns up.",
            "critical_success": "You watch six respectable people swap spoons in total silence. One spots you, winks, and leaves a teaspoon and a banknote on the bench.",
            "success": "You see a kindly old woman wait, sigh and feed the pigeon. You go and say hello after all.",
            "mild_success": "You see a hat and a flask and no face. Still, a good flask.",
            "mild_failure": "The pigeon finds you in the bush and will not stop cooing about it.",
            "failure": "The bush is mostly nettle.",
            "critical_failure": "A park keeper finds you in the bush with a teaspoon and has a number of questions.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Write back that you know nothing",
            "description": "Honesty. Then close the window.",
            "critical_success": "'Exactly what a Keeper would say,' comes the reply, with a recipe for the best scones you will ever bake.",
            "success": "Your friend takes it well and goes back to writing about their roses. Much nicer.",
            "mild_success": "The letters carry on, spoon-free, mostly about their knees.",
            "mild_failure": "'Then why did you write?' says the reply. Fair.",
            "failure": "The pigeon delivers an empty envelope, very slowly, while looking at you.",
            "critical_failure": "Your cutlery drawer is empty by morning. There is a single feather in it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
