# The Detention Choir

EVENT = {
    "id": "school_detention_choir",
    "stages": ["teen"],
    "title": "The Detention Choir",
    "description": (
        "You are in detention for something minor and probably unfair. The "
        "supervising teacher has fallen asleep, and the room is silent apart "
        "from the clock.\n\n"
        "Then the boy in the corner hums a single note. Someone else joins in "
        "on a lower one. It's getting harmonious, and everyone is looking at "
        "you."
    ),
    "options": [
        {
            "label": "Take the high part",
            "description": "Everyone needs a soprano.",
            "critical_success": "Your voice soars. The sleeping teacher weeps in his sleep and the caretaker comes to listen at the door. You are asked to sing at the summer fete.",
            "success": "The harmony is lovely. By the end the whole room is swaying and you are, briefly, the most popular person in detention.",
            "mild_success": "You hit most of the notes. A few were close.",
            "mild_failure": "You go for a high note and your voice cracks loudly. Everyone pretends to cough.",
            "failure": "Your note wakes the teacher, who gives the whole room another week for 'noise'. They blame you.",
            "critical_failure": "Your voice breaks the clock, two windows and the teacher's tea. The headteacher arrives, looking pale. Nobody will tell you what she said.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make drum noises",
            "key": "beatbox_underneath",
            "description": "Add a beat with your mouth.",
            "critical_success": "Your beats are so good that the teacher wakes up and starts tapping. Now everybody wants you at everything.",
            "success": "Your beatboxing glues the choir together. Someone calls it the best detention they've ever had.",
            "mild_success": "You keep a steady rhythm. Only some of it is spit.",
            "mild_failure": "Your rhythm slips and the choir turns into a very slow polka.",
            "failure": "You spit on the boy in front. The choir stops and he takes it very personally.",
            "critical_failure": "You run out of breath, sound like a broken radiator and the entire room cannot stop laughing. It lasts weeks.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rebel_garage_band"}]},
                    "success": "Your practice with the band Grievous Toast pays off. The whole detention joins in with your beat.",
                    "mild_success": "It's a bit loud for detention. You learnt to play that loud in a garage.",
                    "failure": "You beatbox as loudly as your band, Grievous Toast. The windows buzz and the boy in front takes it personally.",
                }
            ],
        },
        {
            "label": "Do your homework",
            "description": "You are here to learn. Sort of.",
            "critical_success": "You finish three assignments in perfect silence and the choir sings softly to help you concentrate. You leave with straight As and a standing ovation.",
            "success": "You get all your homework done. The choir is a bit hurt but they'll live.",
            "mild_success": "You do half your homework and hum half a song.",
            "mild_failure": "You can't concentrate with a choir going and your homework ends up with several musical notes in it.",
            "failure": "You are told you're 'not a team player' by a boy holding a note for forty seconds.",
            "critical_failure": "The choir switches to a mournful hymn about your homework. It's genuinely hard to ignore.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Wake the teacher",
            "description": "He'll want to see this. Or not.",
            "critical_success": "The teacher wakes, hears the choir and says it's the finest sound he's heard in years. Detention is cancelled and cake appears.",
            "success": "The teacher wakes up, listens, then lets everyone go early out of pure surprise.",
            "mild_success": "He wakes, sighs, and tells you all to keep it down, but smiles while he does it.",
            "mild_failure": "He wakes up grumpy and makes detention ten minutes longer for 'singing without permission'.",
            "failure": "He wakes up, shouts, and gives you detention for the detention.",
            "critical_failure": "He wakes up terrified, falls off his chair, and the incident report names you. It uses the word 'choir' eleven times.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
