# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_pennywhistle_results [waiting_rooms/pennywhistle_results.py]: be_pennywhistle on a win (in 5 to 12 days)
# --- End of story links ---

# They've Called Somebody Else

EVENT = {
    "id": "wait_wrong_name",
    "stages": ["young_adult", "adult", "senior"],
    "title": "They've Called Somebody Else",
    "description": "The nurse calls 'Mr or Mrs Pennywhistle'. That isn't you. Nobody stands. You've been waiting an hour and a half.",
    "options": [
        {
            "label": "Be Pennywhistle",
            "description": "Just for ten minutes.",
            "critical_success": "Pennywhistle is in superb health and owed a free flu jab. You leave with both.",
            "success": "You get seen, say very little and slip away.",
            "mild_success": "You get seen, and also get Pennywhistle's advice about bunions.",
            "mild_failure": "They ask for Pennywhistle's date of birth and you guess the year of a famous battle.",
            "failure": "The real Pennywhistle arrives, and is large.",
            "critical_failure": "You're booked in to have Pennywhistle's ears washed out, and they do not take no for an answer.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"health": "+M"},
            "difficulty": "hard",
            "failure_effects": {"stress": 20},
            "conditions": {
                "personality": {
                    "daring": {"min": 1},
                }
            },
        },
        {
            "label": "Politely complain",
            "description": "An hour and a half is a long time.",
            "critical_success": "The practice manager apologises with tears, a biscuit and the next slot for life.",
            "success": "They find your name under a coffee stain and take you straight in.",
            "mild_success": "They'll see you next, after Pennywhistle, whoever that is.",
            "mild_failure": "You're told there's a poster about patience.",
            "failure": "You're read the poster about patience.",
            "critical_failure": "Your file gets a red sticker shaped like a cross face.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Keep waiting",
            "description": "Good things come to those who wait.",
            "critical_success": "You're so patient that they let you choose your own doctor and your own chair.",
            "success": "Your name comes up eventually, and it's a quick visit.",
            "mild_success": "You're seen five minutes before closing.",
            "mild_failure": "Then it's lunch time, and you're still waiting.",
            "failure": "They forget you until the lights go off.",
            "critical_failure": "You're locked in overnight and sleep on a leaflet rack.",
            "checks": {"happiness": 1},
            "effects": {"health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Find Pennywhistle",
            "description": "Someone should.",
            "critical_success": "You find them asleep by the radiator. They're so grateful that they knit you something and slip money into it.",
            "success": "You find them in the car park. Everyone is pleased.",
            "mild_success": "You find a Pennywhistle, but not the right one.",
            "mild_failure": "You wake a sleeping stranger who had a bad night.",
            "failure": "While you're out looking, your name is called.",
            "critical_failure": "You shout 'Pennywhistle' in the street and a goose answers. It follows you home, demanding an appointment.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Check the car park first",
            "description": "You know where people like Pennywhistle go.",
            "critical_success": "There they are, with a flask and a spare biscuit for you. The nurse calls you next out of pure relief.",
            "success": "You find them first time. The nurse is so grateful that you're seen straight away.",
            "mild_success": "They're there, but insist on finishing a crossword first.",
            "mild_failure": "You find a Pennywhistle, but it's the one from a different car park.",
            "failure": "The car park is empty and you've lost your seat.",
            "critical_failure": "You knock on every window and set off an alarm.",
            "conditions": {
                "happened": [
                    {
                        "event": "wait_wrong_name",
                        "option": "find_pennywhistle",
                        "outcome": "big_win",
                    }
                ]
            },
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
    ],
}
