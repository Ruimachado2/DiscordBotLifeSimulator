# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_pufferfish_class [dating_disasters/after_date_pufferfish_class.py]: make_a_sandwich_instead on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Couples Cookery, Extreme Edition

EVENT = {
    "id": "date_pufferfish_class",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Couples Cookery, Extreme Edition",
    "description": (
        "You've gone to a cookery class for singles. The chef is a tiny man "
        "in a very tall hat who has never smiled.\n\n"
        "Tonight's dish is pufferfish. 'Cut it wrong,' he says, 'and you "
        "will not need dessert.' Your partner for the evening has already "
        "dropped their knife twice."
    ),
    "options": [
        {
            "label": "Eat what you made",
            "description": "Have faith in your knife skills.",
            "critical_success": "Your pufferfish is perfect. The chef smiles for the first time in forty years. Your cooking partner falls for you on the spot. You start dating.",
            "success": "Your dish is delicious and you're both still alive. Celebrating that brings you closer. You start dating.",
            "mild_success": "Your lips go a bit numb, but it's fine. Your cooking partner thinks you're very brave and asks you out.",
            "mild_failure": "Your whole face goes numb. You spend the rest of the evening talking like a ventriloquist.",
            "failure": "You spend the night in hospital with your cooking partner holding your hand, mostly out of guilt.",
            "critical_failure": "You eat your own homework at a pufferfish cookery class. The chef gives you a gold star, posthumously.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "sets": {"partner": "dating"},
            "deadly": "Ate their own homework at a pufferfish cookery class",
            "critical_success_sets": {"flags": ["mood_in_love"]},
        },
        {
            "label": "Let your cooking partner do the cutting",
            "description": "You'll do the garnish. Garnish is safe.",
            "critical_success": "Your partner cuts it beautifully and your parsley sprig makes the chef weep. You go for drinks after and start dating.",
            "success": "Teamwork! The dish is lovely and so is your partner. You start dating.",
            "mild_success": "The fish is fine and the garnish is lopsided. Your partner finds it endearing and asks for your number.",
            "mild_failure": "Your partner cuts their finger. You faint. The chef finishes the fish himself, sighing.",
            "failure": "Your partner refuses to let you near anything. You spend the class washing up, alone.",
            "critical_failure": "Your partner turns out to be the chef's ex. The class becomes a three-hour argument in the middle of which you are given a mop.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Make a sandwich instead",
            "description": "There's bread in the corner. Nobody dies of bread.",
            "critical_success": "Your sandwich is so good that the whole class abandons the fish and eats it. The chef asks for the recipe.",
            "success": "You make a lovely cheese sandwich. Everyone envies you. Nobody goes to hospital.",
            "mild_success": "A decent sandwich, though the chef glares at it like it insulted his mother.",
            "mild_failure": "The bread is decorative. It's plaster. You find out at the first bite.",
            "failure": "The chef throws you out for 'disrespecting the fish'. The fish watches you go.",
            "critical_failure": "The chef is so offended by your sandwich that he challenges you to a cook-off. You lose. He makes you wear the tall hat home.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "critical_success": "You bake the bread first. The chef takes one bite, removes his very tall hat and smiles for the first time on record.",
                    "success": "You make a cheese sandwich on bread you baked between demonstrations. The whole class abandons the fish.",
                    "failure": "Even your bread cannot save you. The chef throws you out and keeps the loaf.",
                }
            ],
        },
        {
            "label": "Seduce the chef",
            "description": "He's grumpy, but he has lovely hands.",
            "critical_success": "Behind the grumpiness is a soft heart and a talent for puddings. The chef asks you out. You start dating, and eat very well.",
            "success": "The chef blushes, smiles and drops a pan. He asks you to dinner. You start dating.",
            "mild_success": "The chef doesn't smile, but he gives you his number on a fish-shaped card.",
            "mild_failure": "The chef thinks you're asking for a refund and gives you one, coldly.",
            "failure": "The chef makes you demonstrate pufferfish cutting to the class as punishment for flirting.",
            "critical_failure": "The chef is flattered, then furious, then flattered again, then he throws a fish at you. It was the fish.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
            "sets": {"partner": "dating"},
            "money_gained": {"mild_failure": "+S"},
        },
    ],
}
