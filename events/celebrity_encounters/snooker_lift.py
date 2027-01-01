# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_dennis_rings [celebrity_encounters/dennis_rings.py]: play_imaginary_snooker on a win (in 3 to 10 days)
# --- End of story links ---

# Stuck in the Lift with the Snooker Champion

EVENT = {
    "id": "celeb_snooker_lift",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Stuck in the Lift with the Snooker Champion",
    "description": (
        "The lift at the leisure centre has stopped between floors. With you is a retired "
        "snooker champion, Dennis 'The Chalk' Pomfrey, who is holding a trophy and a "
        "slightly squashed sausage roll.\n\n"
        "He is very calm. He says the lift will be fixed 'in about an hour, or a frame, "
        "depending'. He asks if you play."
    ),
    "options": [
        {
            "label": "Play imaginary snooker",
            "description": "He's got a cue. You've got hands.",
            "critical_success": "You clear the table with an imaginary 147. Dennis weeps, shakes your hand and says it's the best he's seen since 1987.",
            "success": "You win a frame, narrowly. Dennis says you've 'got the temperament' and writes his number on your arm.",
            "mild_success": "A close game. You lose, but he says your imaginary safety shot was 'cheeky' and that is enough.",
            "mild_failure": "You miss an easy imaginary black. Dennis winces as though it were a real one.",
            "failure": "You knock the imaginary pot off the imaginary table and he insists on a recount of the entire game.",
            "critical_failure": "You swing your arm and hit the emergency button. The alarm goes off for forty minutes and Dennis never plays again.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Share his sausage roll",
            "description": "It's been in his pocket since the semi-final.",
            "critical_success": "It's a beautiful moment. He tells you the secret of the perfect break over crumbs, and you remember it for ever.",
            "success": "He gives you half. It is warm and oddly good. You swap stories about worst days at work.",
            "mild_success": "You eat the sausage roll. It's only a little flat, and tastes of pocket.",
            "mild_failure": "It turns out to be a sausage roll from last Tuesday. You're quiet for some time.",
            "failure": "Dennis explains the roll is a good-luck charm and you've eaten it. He is polite, which is worse.",
            "critical_failure": "A large flake of pastry goes down the wrong way. Dennis knows only snooker first aid, and pots you gently in the back with the cue.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "success": "He gives you half. It is warm and oddly good. You swap stories about your worst days.",
                }
            ],
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": -15},
            "deadly": "Choked on a world champion's sausage roll",
        },
        {
            "label": "Ask for tips on staying calm",
            "description": "He's famous for it. You are not.",
            "critical_success": "He teaches you a breathing trick, a slow count and a way of looking at a spot on the wall. You feel calm for a week.",
            "success": "His advice is to 'chalk up and think about nothing'. It works so well that you nearly miss the rescue.",
            "mild_success": "He tries to help, but gets sidetracked by a story about a pigeon in the 1994 final. It's quite soothing.",
            "mild_failure": "His main tip is 'don't panic', which makes you panic, and he notices.",
            "failure": "You try the chalking technique with an invisible cue and trip over the trophy.",
            "critical_failure": "You faint, which is calm in a way. Dennis fans you with the trophy and tells the firemen you were 'in the zone'.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "intelligence": "+XS"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Pretend you've never heard of him",
            "conduct": "selfish",
            "description": "A hard-hearted choice, but a bit funny.",
            "critical_success": "He is so charmed to be unrecognised that he takes you out to lunch afterwards and stays your friend for years.",
            "success": "He laughs out loud and says it's the nicest thing to happen all year. He teaches you the rules over a game of I-spy.",
            "mild_success": "He plays along, though you catch a hint of hurt around his moustache.",
            "mild_failure": "You say you thought snooker was 'that one with the little horses'. The silence is long.",
            "failure": "He is very hurt. He shows you his trophy cabinet through photos on his phone, one by one, for an hour.",
            "critical_failure": "He takes it badly and says nothing. When the doors open, he hugs the lift attendant and leaves you in there.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Juggle to pass the time",
            "description": "No unicycle. The lift is small enough.",
            "critical_success": "Three balls of snooker chalk and his sausage roll, all aloft. Dennis says it is the finest break he has ever seen.",
            "success": "You juggle until the lift moves. Dennis applauds with real feeling.",
            "mild_success": "You drop the sausage roll once and he forgives you.",
            "mild_failure": "The ceiling is lower than you thought.",
            "failure": "You drop his trophy. It dents.",
            "critical_failure": "The sausage roll goes through the hatch in the roof and is never seen again.",
            "conditions": {"experiences": ["juggling"]},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
