# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   household_the_long_night [vampire_household/household_the_long_night.py]: any option (in 1 to 2 days)
# --- End of story links ---

# By Invitation, the ending: joining the household (member_vampires), as its
# human or, if they ask, as a vampire. Every option tidies the working flags.

EVENT = {
    "id": "household_the_book_by_the_door",
    "title": "The Book by the Door",
    "description": "Mr Hobday has hung up his apron. On the hall table is the household book, with a pen, and Lady Sallow standing beside it in the good cape.\n\n'We have watched you,' she says, 'mostly from the ceiling. There is a place here, if you'd like it and if you're suited. Take your time. We have plenty.'",
    "once": True,
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human"},
    "after": {"event": "household_the_long_night", "in_days": [1, 2]},
    "options": [
        {
            "label": "Sign as the household's human",
            "key": "sign_as_the_human",
            "description": "Stay as you are, with a key and a title.",
            "critical_success": "Your name goes in under sixty-one years of Hobday. He gives you his key, his slippers and the seed cake recipe. You are Of the Household.",
            "success": "You sign. Lady Sallow blots it herself and hands you the key. You are Of the Household.",
            "mild_success": "You're taken on, on a month's trial that everyone immediately forgets about. You are Of the Household.",
            "mild_failure": "She reads your name, thinks for a very long time and says 'perhaps next century'. You walk home.",
            "failure": "The pen leaks across three hundred years of signatures. You're shown the door, kindly.",
            "critical_failure": "You sign in red biro. Lady Sallow has to be fanned. Mr Hobday puts his apron back on.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["member_vampires"]},
            "choice_sets": {
                "flags": [
                    "-household_reliable",
                    "-household_manners",
                    "-household_defended",
                    "-household_truce",
                ]
            },
        },
        {
            "label": "Remind her of the truce",
            "key": "remind_her_of_the_truce",
            "description": "You got them a peace. That ought to count.",
            "conditions": {"flags": ["household_truce"]},
            "critical_success": "'The first quiet week since 1809,' she says. She writes your name in herself, in gold. You are Of the Household.",
            "success": "'True,' says Lady Sallow, and turns the book to face you. You are Of the Household.",
            "mild_success": "She says truces don't last, but good staff might. You are Of the Household.",
            "mild_failure": "She says she'd grown rather fond of the feud. There's no place for you, after all.",
            "failure": "The loudspeaker starts up outside. 'You were saying?' says Lady Sallow, and sees you out.",
            "critical_failure": "She hadn't agreed to the bit about the hat. You're shown out without your coat.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["member_vampires"]},
            "choice_sets": {
                "flags": [
                    "-household_reliable",
                    "-household_manners",
                    "-household_defended",
                    "-household_truce",
                ]
            },
        },
        {
            "label": "Ask to be turned into a vampire",
            "key": "ask_to_be_turned",
            "description": "You'll BE a vampire: never ageing, always hunted. And Of the Household.",
            "critical_success": "She does it with exquisite manners and gives you the turret room. You're a vampire, and Of the Household, for a very long time.",
            "success": "A polite nip, a long nap and you wake with fangs. You're a vampire now, and Of the Household.",
            "mild_success": "She turns you, though she has to look up how. You're a slightly lopsided vampire, and Of the Household.",
            "mild_failure": "'One doesn't ask,' she says, 'on the first century.' You stay human, and there's no place for you now.",
            "failure": "She is shocked. In her day one waited to be offered. You're seen to the door, still human.",
            "critical_failure": "You bare your neck across the hall table and knock the ink over the book. You're out, and still very much human.",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_vampire"]},
                    "success": "'Back again?' says Lady Sallow, and obliges. The fangs fit just as they did. You're a vampire, and Of the Household.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "health": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"form": "vampire", "flags": ["member_vampires"]},
            "choice_sets": {
                "flags": [
                    "-household_reliable",
                    "-household_manners",
                    "-household_defended",
                    "-household_truce",
                ]
            },
        },
        {
            "label": "Thank her and walk home",
            "key": "walk_home",
            "description": "A kind offer. You like your own front door.",
            "critical_success": "She thinks no less of you, and sends you home with a hamper and Mr Hobday's best umbrella.",
            "success": "You part as friends. She waits on the step until you're safely round the corner.",
            "mild_success": "She's a little sorry, and so are you, for about a street.",
            "mild_failure": "She shuts the book harder than she needs to. You walk home.",
            "failure": "It's raining, nobody offers a lift and a bat follows you, sighing.",
            "critical_failure": "You thank her with a friendly slap on the back. The dust alone takes a week to settle.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "choice_sets": {
                "flags": [
                    "-household_reliable",
                    "-household_manners",
                    "-household_defended",
                    "-household_truce",
                ]
            },
        },
    ],
}
