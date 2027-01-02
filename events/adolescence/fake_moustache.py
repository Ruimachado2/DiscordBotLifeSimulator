# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rebel_maureens_wall [adolescence/maureens_wall.py]: try_the_moustache on high failure (in 40 to 110 days)
# --- End of story links ---

# The Fake Moustache

EVENT = {
    "id": "rebel_fake_moustache",
    "stages": ["teen"],
    "title": "The Fake Moustache",
    "description": (
        "The new horror film at the cinema is only for over-18s. You're not 18. But you have a fake moustache from a joke shop, a long coat from your grandad and a friend who's willing to sit on your shoulders.\n\nThe woman checking tickets is Maureen. She is very big and she has seen it all."
    ),
    "options": [
        {
            "label": "Try the moustache",
            "description": "Deep voice. Confident nod.",
            "critical_success": "Maureen calls you 'sir', gives you free popcorn and asks your advice on her pension.",
            "success": "You stroll past Maureen like a man of the world. The film is terrifying. Worth it.",
            "mild_success": "Maureen lets you in, but the moustache falls into your popcorn during the scary bit.",
            "mild_failure": "Maureen peels the moustache off without a word and hands it back to you.",
            "failure": "Maureen keeps the moustache. It's on the wall behind the counter now, with all the others.",
            "critical_failure": "Maureen rings your mum. Your mum turns up in her dressing gown and sits next to you for the whole children's film.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Two in one long coat",
            "key": "two_in_a_trench_coat",
            "description": "Your friend on your shoulders. Classic.",
            "critical_success": "Maureen is so impressed by the effort that she lets you both in and gives you a round of applause.",
            "success": "It works! You watch the whole film as one very tall person.",
            "mild_success": "You get in, but have to stay in the coat the whole time. It's hot. Very hot.",
            "mild_failure": "You make it to the ticket desk before your friend sneezes and you both topple over.",
            "failure": "You fall down the cinema steps in a single heap of coat.",
            "critical_failure": "The top half of the coat falls into the sweet shelves. They all come down, forty drawers of sweets, and you are at the bottom. They find the moustache first.",
            "checks": {"fitness": 1, "social": 1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -20},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} takes the top half and does the deep voice. You watch the whole film through a buttonhole.",
                    "mild_success": "It works, but {friend} will not stop eating popcorn onto your head.",
                    "failure": "{friend} laughs from the top of the coat, and you both go down the cinema steps in a heap.",
                }
            ],
            "deadly": "Buried under an avalanche of pick-and-mix",
        },
        {
            "label": "Watch the kids' film instead",
            "description": "It's about a talking sock. It's had good reviews.",
            "critical_success": "The sock film is a masterpiece. You cry three times and buy the soundtrack.",
            "success": "A surprisingly good film. You'd never admit it.",
            "mild_success": "It's fine. A child behind you explains every scene loudly.",
            "mild_failure": "Your crush walks in with friends and sees you at the sock film. Alone.",
            "failure": "The sock film is so sad you sob loudly and a five-year-old offers you a tissue.",
            "critical_failure": "It's a sing-along screening. You are dragged to the front by a mascot to sing the sock song.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-XS"},
            "money_lost": {"critical_success": "-XS"},
        },
        {
            "label": "Watch it at a mate's house",
            "description": "Their big brother has a dodgy copy of it.",
            "critical_success": "Best night ever. Popcorn, screaming and a sleepover. The copy is even the right film.",
            "success": "A great film and a great night. Nobody needed a moustache.",
            "mild_success": "Half the film is in Portuguese, but you can still follow it.",
            "mild_failure": "The disc turns out to be a video of somebody's wedding. You watch it anyway. It's quite moving.",
            "failure": "The film is so scary you don't sleep for a week.",
            "critical_failure": "You're so scared you scream and fall backwards through the mate's mum's glass coffee table.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
