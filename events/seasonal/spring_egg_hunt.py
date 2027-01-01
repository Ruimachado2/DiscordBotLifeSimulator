# The Great Egg Hunt

EVENT = {
    "id": "season_spring_egg_hunt",
    "season": "spring",
    "weight": 2,
    "title": "The Great Egg Hunt",
    "description": (
        "The park's spring Easter egg hunt has a new prize this year: a "
        "golden egg, hidden somewhere among the blossom trees, worth a "
        "small fortune in chocolate and a mysterious envelope.\n\n"
        "The starting whistle blows. Within seconds, a pensioner has "
        "rugby-tackled a teenager into a daffodil bed. It's gone feral."
    ),
    "options": [
        {
            "label": "Hunt for the golden egg",
            "description": "Elbows out. It's spring and you are hungry.",
            "difficulty": "hard",
            "critical_success": "You spot the golden egg in a bird box, climb the tree in one bound and raise it high as the crowd gasps. The envelope holds a huge cheque from the council. You are the Easter legend of the decade.",
            "success": "After an epic sprint, a hedge dive and a tense stand-off with a small child, the golden egg is yours. The chocolate alone weighs a kilo.",
            "mild_success": "You find a silver egg, not the golden one, but it still comes with a decent pile of chocolate and some respect.",
            "mild_failure": "You find an egg! It's a real egg. A duck would like it back, urgently.",
            "failure": "You get tangled in a blossom tree while a toddler walks past holding the golden egg. You get down eventually, scratched and humbled.",
            "critical_failure_effects": {"health": -22},
            "critical_failure": "You're flattened by a stampede of grandparents with wicker baskets. When you come to, someone has drawn a bunny on your face and taken your shoes.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "critical_success_effects": {"money": "+XXL"},
            "money_lost": {"critical_failure": -50},
        },
        {
            "label": "Become the hunt's referee",
            "description": "Somebody has to bring law to this chocolate wasteland.",
            "critical_success": "With one whistle and a booming voice you restore order, settle seven disputes and get a round of applause. The organisers ask you to run next year's hunt.",
            "success": "You calm the crowd, hand out fair prizes and earn the gratitude of many sticky parents. A peacekeeper is born.",
            "mild_success": "You keep the peace on one side of the park. The other side is lost to anarchy, but you did your bit.",
            "mild_failure": "Nobody recognises your authority. A child gives you a yellow card. You're not sure where they got it.",
            "failure": "Both teams turn on the referee. You are pelted with foil wrappers and retreat behind the ice-cream stand.",
            "critical_failure": "You blow the whistle so hard you faint into the duck pond. The hunt continues around you. Somebody hides an egg in your hood.",
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You chaired worse than this on the council. You calm the crowd, hand out fair prizes and a peacekeeper is re-born.",
                    "failure": "Both teams remember how you voted on the car park. You retreat behind the bandstand under foil fire.",
                },
            ],
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Hide the eggs somewhere evil",
            "description": "If it's going to be chaos, make it legendary chaos.",
            "critical_success": "Your fiendish hiding spots are the talk of the town: an egg in a police officer's hat, one inside a hollow gnome, one on the bandstand roof. The park asks you to be Chief Egg Hider forever.",
            "success": "Your eggs are hidden so cleverly that the hunt lasts all afternoon, and everyone agrees it's the best one ever.",
            "mild_success": "Your hiding spots are brilliant, if slightly too brilliant. Three eggs are still out there. Some squirrels are very happy.",
            "mild_failure": "You hide an egg in a bin, which is emptied before anyone finds it. Complaints are made.",
            "failure": "You hide them all so well that nobody finds a single egg. The crowd is furious. You are photographed for the local paper's 'Villain of Spring'.",
            "critical_failure": "You forget where you hid them. Weeks later, in the summer heat, the park develops a mysterious chocolate smell and an ant problem.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Sit on a bench and watch",
            "description": "Best show in town, and it's free.",
            "critical_success": "From your bench you watch a perfect spring afternoon of glorious chaos, a stranger shares their hot cross buns and a stray egg rolls right into your lap. Peak spring.",
            "success": "Sunshine, blossom and grown adults fighting over chocolate. You laugh until your sides ache.",
            "mild_success": "It's a lovely show, but the hay fever kicks in halfway and you sneeze through the finale.",
            "mild_failure": "A runaway pram full of eggs knocks over your coffee. Nobody apologises; they're too busy hunting.",
            "failure": "The hunt spills over onto your bench. You're trampled, egged and accused of hoarding.",
            "critical_failure": "A goose decides your bench is its bench. The goose is right. You lose the bench, your sandwich and your hat.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
