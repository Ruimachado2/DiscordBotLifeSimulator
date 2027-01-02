# The Team Name

EVENT = {
    "id": "date_pub_quiz_team_name",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Team Name",
    "description": (
        "Your date has brought you to their regular pub quiz, where they are "
        "on a team of eight very serious people called 'Quizzy Rascals'. They "
        "welcome you with handshakes. One of them has a clipboard and a "
        "stopwatch.\n\n"
        "'We need a name for the guest,' says the clipboard. 'It goes on the "
        "sheet.'"
    ),
    "options": [
        {
            "label": "Take your team seriously",
            "description": "Answer everything. Win for them.",
            "critical_success": "You know the capital of a country nobody has heard of and win the entire quiz. The Quizzy Rascals lift you onto a chair and your date looks at you as though you've grown wings.",
            "success": "You answer six questions in a row and the team treats you like a hero. Your date says they want to keep you, and then goes pink.",
            "mild_success": "You get a few right and one gloriously wrong. The team forgives you, mostly because it was the music round.",
            "mild_failure": "You confidently answer a question and the team hushes you: the answer was a trick. The clipboard writes your name in red.",
            "failure": "You give the wrong answer on the tiebreaker and cost the team a free bag of crisps. Your date says it's fine, and means it less than they say.",
            "critical_failure": "You swear on the quiz-master's honour that you know the answer, then write 'Beethoven' for the capital of France. The team does not speak to you for the rest of the night.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S", "intelligence": "+XS"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_pub_quiz_ringer"}]},
                    "success": "Sitting next to that anorak taught you a lot. You get six in a row, including one on moons that isn't in any book.",
                    "mild_success": "You answer one with something the man in the anorak told you. It is sort of correct.",
                    "failure": "The tiebreaker is 'name three fruits'. You hear yourself say 'Plenk'.",
                }
            ],
        },
        {
            "label": "Name yourself 'Dave'",
            "description": "Keep it simple. Pick something very forgettable.",
            "critical_success": "Dave becomes the team's lucky mascot. The quiz-master calls him a legend, and your date gets so many drinks sent over in your honour they have to sit down.",
            "success": "Dave is a hit. The team toasts Dave all night, and your date finds it very funny that you picked a name that wasn't yours.",
            "mild_success": "Dave raises a small laugh and a couple of eyebrows. Your date quietly keeps calling you Dave for the rest of the evening.",
            "mild_failure": "There is already a Dave on the team, and he is hurt. The clipboard changes you to 'Other Dave'.",
            "failure": "A different Dave across the room stands up and says he's never met you. Your date has to explain.",
            "critical_failure": "The real Dave turns out to be the quiz-master. He announces that you are a fraud, with a drum roll, over the microphone.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Make a better team name",
            "description": "The Quizzy Rascals need a new name.",
            "critical_success": "Your name, 'Les Quizerables', is so good the whole pub claps. The team change their name for ever and make you honorary captain, and your date glows.",
            "success": "Your new name gets a groan and a giggle. The team keeps it for the night and your date admits it is better.",
            "mild_success": "The team lets you suggest the name but keeps the old one. You are a little hurt, and a little bit respected.",
            "mild_failure": "You suggest a pun nobody gets. You explain it twice. It does not improve.",
            "failure": "The clipboard says the team name has been the same for eleven years and is part of their heritage. Your date goes very quiet.",
            "critical_failure": "The team hears your idea and takes it as an insult. They vote you out and your date has to explain to eight people why they dated you.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_pub_quiz_ringer"}]},
                    "success": "You suggest 'Glorb, Plenk and Tuesday'. There is a long pause, then applause. The clipboard writes it down in pen.",
                    "mild_success": "You explain where 'Plenk' comes from. They keep the name and doubt the story.",
                    "failure": "Your suggestion is 'Plenk'. It is not a fruit, a name or anything, and the clipboard says so.",
                }
            ],
        },
        {
            "label": "Hide in the toilets for the music round",
            "description": "Nothing in life is worth a music round.",
            "critical_success": "You return to find the music round was, in fact, entirely cancelled and everyone has been talking about you fondly. Your date says they like a person who knows their limits.",
            "success": "You come back just in time for the picture round. Your date has covered for you and thinks it's cute.",
            "mild_success": "You miss the round but nobody minds. Your date saves you a seat and half a bag of crisps.",
            "mild_failure": "You hide a bit too long and miss two rounds. The clipboard gives you a look that could freeze soup.",
            "failure": "A member of the team finds you in the cubicle. 'We need you,' they say. 'It is Abba.'",
            "critical_failure": "You are locked in the toilets by accident and found by the quiz-master at closing time. Your date has left, and the team has won without you.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
    ],
}
