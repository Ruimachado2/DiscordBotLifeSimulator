# The Mob with Pitchforks

EVENT = {
    "id": "vamp_pitchfork_mob",
    "forms": ["vampire"],
    "weight": 1.5,
    "weight_grows": 0.5,
    "no_tokens": True,
    "title": "The Mob with Pitchforks",
    "description": (
        "A crowd of villagers is marching up your road with flaming "
        "torches and pitchforks. Someone has a banner that says "
        "'NO VAMPIRES IN OUR VILLAGE (PLEASE)'.\n\n"
        "It's very polite for a mob. But they've definitely got your "
        "address."
    ),
    "options": [
        {
            "label": "Address the mob from the balcony",
            "description": "A rousing speech about tolerance.",
            "critical_success": "Your speech is so stirring that the mob builds you a statue, renames your street after you and holds a candlelit vigil every year.",
            "success": "Your speech is so moving that the mob turns their torches into a candlelit vigil. You're made honorary villager.",
            "mild_success": "The mob calms down and goes home, but someone heckles 'then why is your house always dark?' and you have to keep the lights on all month.",
            "mild_failure": "A pitchfork sails past your ear mid-sentence. Then a turnip. You cut the speech short and finish it later by letter.",
            "failure": "Someone throws a pitchfork during the speech. It's not a good throw, but it's a good enough throw.",
            "critical_failure": "The balcony gives way halfway through and you land in the mob, who are as surprised as you are. You crawl home bruised, prodded and without your cape.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"health": "-S", "social": "+L", "stress": "-M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Gave an inspiring speech to the angry mob, who were not inspired",
        },
        {
            "label": "Escape through the secret tunnel",
            "description": "Every vampire has a secret tunnel.",
            "critical_success": "The tunnel leads to the pub on quiz night. You win the quiz and a round of drinks while the mob searches your empty attic.",
            "success": "The tunnel leads to the pub. You have a quiet drink while the mob searches your empty house.",
            "mild_success": "The tunnel works, but it comes out in the vicar's cellar. You wait among the communion wine until the mob goes home.",
            "mild_failure": "The tunnel is flooded. You wade out the other end soaked and shivering, with a frog in your pocket, but unseen.",
            "failure": "The tunnel has caved in. You're stuck halfway with your feet sticking out of a flower bed.",
            "critical_failure": "The tunnel comes out in the middle of the mob's meeting point. You pop up like a mole. Everyone stares. Everyone screams. You get the worst of it.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"health": "-S", "stress": "-M"},
            "failure_effects": {"health": "-L", "stress": "+M"},
        },
        {
            "label": "Bribe them to go home",
            "description": "Everyone has their price.",
            "critical_success": "The mob turns into a street party and invites you. By midnight they're toasting you, and their leader has painted a 'Vampires Welcome' sign.",
            "success": "Each villager gets an envelope and a free bottle of wine. The mob dissolves into a pleasant street party.",
            "mild_success": "Most of the mob takes the money and goes home. Two stubborn ones stay on your lawn all night, toasting marshmallows on their torches.",
            "mild_failure": "They take the money and leave, but they've pencilled in another mob for next Friday and sent you an invoice for it.",
            "failure": "They take the money and then come back for more the next week.",
            "critical_failure": "They take the money and tell the next village, who send a mob, and then the village after that. You are now a very popular stop.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Join the mob",
            "description": "Grab a torch. Blend in.",
            "critical_success": "You lead the chanting so well they elect you mob leader for life. At your suggestion, they search every house in the village except yours.",
            "success": "You march with them all night, shouting 'where is the vampire?' louder than anyone. They give up at dawn and you go home.",
            "mild_success": "You blend in, but someone hands you the biggest torch, and you spend the night holding fire at arm's length and smiling.",
            "mild_failure": "Someone notices you have no shadow in the torchlight. You say it's a medical condition and leave early, singed and paranoid.",
            "failure": "The sun comes up while you're still marching. The mob finds its vampire.",
            "critical_failure": "The sun rises as the mob reaches your house. You dive into your own coffin through the window and smoulder there for a week.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"health": "-S", "happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Joined the mob hunting the vampire and lost track of time until sunrise",
        },
    ],
}
