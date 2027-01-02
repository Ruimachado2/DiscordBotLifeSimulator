# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   time_karaoke_1987 [time_travel/karaoke_1987.py]: start_a_very_early_karaoke_night on a win (in 4 to 12 days)
# --- End of story links ---

# The pub quiz is somehow in 1987

EVENT = {
    "id": "time_pub_quiz_1987",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Quiz Night, Mostly 1987",
    "description": (
        "You nip to the loo at your local pub quiz and come back to find everyone "
        "in shoulder pads. The jukebox plays a song you haven't heard in decades. "
        "Someone's smoking indoors and nobody minds.\n\n"
        "The quizmaster taps the microphone: 'Round three. Current affairs.'"
    ),
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["time_traveller"]},
                    "success": "You've travelled further than this in a microwave. You win the round and remember to act surprised.",
                    "failure": "You muddle which year you're in, again, and answer with something from last Wednesday. The quizmaster asks you to sit down.",
                }
            ],
            "label": "Answer using your knowledge of the future",
            "description": "You know every winner and all the prices.",
            "critical_success": "You get every single answer right, take the prize, and a man in a bad suit offers you a job. You say no. He looks at you for a long time.",
            "success": "You win the round easily and your team treats you like a genius. You keep quiet about how.",
            "mild_success": "You get most of them. The rest were things that hadn't happened yet, so you make something up.",
            "mild_failure": "You blurt out a future result and everyone laughs, thinking it's a very good joke.",
            "failure": "You say the wrong decade for the capital of a country that has since changed its name. They look at you as if you've been licking the wallpaper.",
            "critical_failure": "You tell a man what his own team will do in the cup final. He's not grateful, and he's very large.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "time_teenage_grandad"}]},
                    "success": "The man at the next stool has your grandad's nose, sixteen years older than when he sat in your form. He buys you a pint and says you remind him of someone.",
                    "failure": "You pay with a card. The man with your grandad's nose squints and says, 'I went to school with someone who carried one of those.'",
                }
            ],
            "label": "Order a pint and blend in",
            "description": "Just have the drink. See what happens.",
            "critical_success": "The pint costs about eighty pence. You get change from a pound and a free bag of pork scratchings, and you drink it with a sense of enormous calm.",
            "success": "The beer's good and the prices are silly and cheap. You fit right in until your phone chimes. Nobody even looks.",
            "mild_success": "The pint's fine, if flat. You chat to a man about moustaches for an hour. He was very helpful.",
            "mild_failure": "You pay with a modern coin. The barman holds it up to the light and calls over three friends.",
            "failure": "You pay with a card, which the barman has never seen. Another man says it's the sort of thing a spy would have.",
            "critical_failure": "The barman looks at your clothes, your card and your haircut, and decides you're a mime and makes you perform. You do not enjoy it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"critical_success": -1},
        },
        {
            "label": "Find the loo and go back in",
            "description": "Maybe the door works both ways.",
            "critical_success": "The loo door opens onto the present on the first go, and you've got a lovely free pickled egg that you somehow brought back.",
            "success": "You step back through the door and the pub is the right year again. Your team asks why you were gone so long.",
            "mild_success": "It works on the third attempt, and you're back with one shoulder pad, which you keep.",
            "mild_failure": "Every door you try leads to a different decade. The seventies are very brown.",
            "failure": "You end up in the pub's cellar in 1993. A man in a flat cap is delighted to see you, and you don't escape for an hour.",
            "critical_failure": "You come back to the present but in the ladies', still in the wrong clothes, with a tray of shot glasses. Everyone is cross.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Start a very early karaoke night",
            "description": "They've got a jukebox. You've got a voice.",
            "critical_success": "You sing a song that won't exist for twenty years. The pub goes wild, and a man in the corner writes down the lyrics and decides to become a rock star.",
            "success": "The crowd cheers wildly. You are the best singer they've ever seen, and someone buys you three pints.",
            "mild_success": "A few people join in and one man cries. It's a decent moment.",
            "mild_failure": "Nobody knows the song, so they just stare. You get a polite cough and a pork scratching.",
            "failure": "A man who 'does the music' for the pub takes offence, and you are asked, quite firmly, to stop.",
            "critical_failure": "You sing the wrong song at the wrong time, and the pub falls silent. Even the jukebox stops, as if to say it's over.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
        },
    ],
}
