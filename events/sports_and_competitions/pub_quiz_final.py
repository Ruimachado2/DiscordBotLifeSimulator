# The Pub Quiz Final

EVENT = {
    "id": "sport_pub_quiz_final",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Pub Quiz Final",
    "description": (
        "Your team, 'Quiz Team Aguilera', has somehow reached the final of the Tuesday Night Quiz League. The other finalists are a table of retired teachers and a man called Dennis who is always alone.\n\n"
        "The tie-break question is: 'How many sides does a hexagon have, plus the number of legs on a spider?'"
    ),
    "options": [
        {
            "label": "Answer with confidence",
            "description": "Fourteen. Say it firmly.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "twilight_marrow_show"}]},
                    "success": "You say fourteen and it is right. Dennis, who you last saw fussing over a marrow, raises his glass a quarter of an inch.",
                    "mild_success": "It is right, but only because the teachers said eleven. Dennis says your marrow had more sense.",
                    "failure": "You say sixteen with enormous confidence. Across the pub, Dennis writes it down to bring up at the next village show.",
                }
            ],
            "critical_success": "Fourteen is correct. The pub erupts, the landlord pours you a free pint and the retired teachers shake your hand very politely.",
            "success": "You say fourteen and it is right. You are given a trophy that is clearly a gravy boat.",
            "mild_success": "It is right, but only because the teachers said eleven. You win by being slightly less wrong.",
            "mild_failure": "You say fourteen, and then change it to twelve. The landlord says 'final answer' and you wish he hadn't.",
            "failure": "You say sixteen with enormous confidence. The retired teachers feel embarrassed for you.",
            "critical_failure": "You answer with the first number that comes into your head. It is your own phone number, read out loud, to the whole pub.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "+XS"},
        },
        {
            "label": "Consult the team",
            "description": "Four heads are better than one.",
            "critical_success": "Between you, you reach a perfect answer and a perfect harmony. You celebrate by sharing a bag of scampi fries.",
            "success": "The team agrees, quietly, on the right answer. For once nobody argues about the Eurovision round.",
            "mild_success": "You get there in the end, after a long argument about whether spiders count as insects.",
            "mild_failure": "The team splits two against two and the answer sheet is torn in half.",
            "failure": "Someone insists spiders have six legs and will not change their mind. You lose by one point.",
            "critical_failure": "The team argument gets so loud the landlord rings the last-orders bell, and the quiz is called off.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
        {
            "label": "Peek at Dennis's answer sheet",
            "description": "A glance is not a crime.",
            "critical_success": "Dennis's sheet says fourteen in neat capitals and you add it to yours before he looks up. He gives you a quiet nod.",
            "success": "You glimpse the answer and copy it. Dennis thanks you for the pen, which was his.",
            "mild_success": "You see a number, but it's only a seven. You write it down with a little more doubt than before.",
            "mild_failure": "Dennis covers his paper with both hands. You look at the ceiling for a long time.",
            "failure": "The landlord catches you looking and gives you a yellow card. A real one, from a football game.",
            "critical_failure": "You are banned from the Tuesday Night Quiz League for a month. Dennis puts it in the newsletter.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "answer_key", "option": "use_the_answer_key"}]
                    },
                    "success": "You've had practice since school. You copy the answer without moving your head, and Dennis thanks you for the pen.",
                    "mild_success": "Your old cheating skills are rusty, but they'll do.",
                    "failure": "One of the retired teachers is the one from the exam hall. She knew you'd do it. Yellow card.",
                }
            ],
        },
        {
            "label": "Go to the toilets and hide",
            "description": "A clever escape.",
            "critical_success": "In the toilets you meet a man who happens to be a geography teacher. He tells you the answer for a packet of crisps.",
            "success": "You come back calm, refreshed and hand-dried. Your team has somehow got it right without you.",
            "mild_success": "You wash your hands for ten minutes and come back to a draw. That's good enough.",
            "mild_failure": "You get locked in the cubicle and have to shout through the door for help.",
            "failure": "You come back to find your team has given up and gone home.",
            "critical_failure": "You come back to find the quiz finished and Dennis wearing your coat as a prize.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "money_lost": {"critical_success": "-XS"},
        },
        {
            "label": "Read the quiz host's mind",
            "key": "read_the_question_master_s_mind",
            "description": "The answer's in there somewhere. Behind the crisps.",
            "conditions": {"flags": ["mut_telepathy"]},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
            "critical_failure": "You announce the landlord's thought instead of the answer. It was about Mr Pemberton. The final is abandoned.",
            "failure": "He is thinking about his tea. You confidently answer 'shepherd's pie'.",
            "mild_failure": "All you get from him is the music from an old TV soap. You guess, wrongly.",
            "mild_success": "The answer is in there somewhere under a worry about the barrels. You dig it out.",
            "success": "'Fourteen,' he thinks, and 'fourteen,' you say. The gravy boat is yours.",
            "critical_success": "You answer before he has finished asking. Dennis-on-his-own starts a slow clap, and watches you very closely.",
        },
    ],
}
