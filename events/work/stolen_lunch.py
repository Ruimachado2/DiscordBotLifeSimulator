# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_stolen_lunch [work/after_work_stolen_lunch.py]: buy_a_tiny_padlock_for_your_tub on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Lunch Thief

EVENT = {
    "id": "work_stolen_lunch",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Lunch Thief",
    "description": "Someone has eaten your lunch from the office fridge for the third time this week. The only clue is a Post-it on the empty tub that says 'Thanks x'.\n\nThe whole floor is pretending to be very busy.",
    "options": [
        {
            "label": "Set a trap",
            "description": "A sandwich with a very strong mustard.",
            "critical_success": "The thief is Derek from IT, who weeps, apologises and brings you a lunch every day for a month.",
            "success": "Accounts goes red, then purple, then confesses to everything. Your lunch is safe from now on.",
            "mild_success": "Someone coughs a bit near the photocopier. You can't prove anything but you feel better.",
            "mild_failure": "Nobody touches it. You eat the mustard sandwich yourself at 3pm with watering eyes.",
            "failure": "The thief swaps your sandwich for a decoy and eats the mustard one on purpose. They leave a thumbs-up note.",
            "critical_failure_effects": {"stress": 25},
            "critical_failure": "The trap works on the managing director. You are now on a 'conversation' with HR and he still smells of mustard.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S", "social": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "work_goose_intern"}],
                        "not_happened": [
                            {
                                "event": "work_goose_intern",
                                "option": "report_him_to_hr",
                                "outcome": ["big_win", "critical_failure"],
                            },
                            {"event": "work_goose_intern_reference"},
                        ],
                    },
                    "success": "The trap catches three small feathers and a full confession from Accounts, who were trying to blame the goose.",
                    "mild_success": "You catch the intern. He is not sorry, but he does leave the crusts.",
                    "failure": "You catch the goose, who has a lanyard and rights. HR sides with the lanyard.",
                }
            ],
        },
        {
            "label": "Write a cross but polite note",
            "key": "write_a_passive_aggressive_note",
            "description": "'To whoever thinks this is funny.'",
            "critical_success": "The note goes round the office and becomes the best thing anyone has read all year. Cake is bought in your honour.",
            "success": "The note is so polite and so frightening that the theft stops at once.",
            "mild_success": "A few people look guilty and the lunches stop for a day.",
            "mild_failure": "Three people sign the note by mistake thinking it is a petition.",
            "failure": "Someone replies on the note with a smiley face. It is the thief and you know it.",
            "critical_failure": "The note is read out at the team meeting, in a silly voice, by your boss. It is now framed in the kitchen.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Buy a tiny padlock for your tub",
            "description": "Security has a price.",
            "critical_success": "The padlock is such a hit that the company orders tiny padlocks for everyone, and you get an Employee of the Month sticker.",
            "success": "Your lunch is safe and the padlock sets a trend. Half the fridge is locked up by Friday.",
            "mild_success": "Your lunch is safe. People call you 'the bank vault' for a week.",
            "mild_failure": "The padlock works but nobody will lend you a stapler now.",
            "failure": "You lose the key down the back of the radiator and have to saw the tub open at your desk.",
            "critical_failure": "The padlock is stuck on for good. You now have a lunch that can never be opened, and a tub that can never be washed.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "stress": "-S"},
        },
        {
            "label": "Bring a lot more lunch",
            "description": "Feed the thief and feed yourself.",
            "critical_success": "The thief turns out to be Brenda from the fifth floor, who starts a lunch club. Everyone brings something and it is lovely.",
            "success": "The thief takes a little and leaves a thank-you note with a fiver in it. Fair enough.",
            "mild_success": "You bring too much, share it out and make a couple of friends. The thief is still free.",
            "mild_failure": "You bring double and still go hungry. The thief is clearly bigger than you thought.",
            "failure": "You bring a feast and the thief takes your tub as well. You eat out of a mug for a week.",
            "critical_failure": "You bring a huge casserole. It is gone in ten minutes and the thief leaves a note saying 'bit salty'.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "social": "+M", "happiness": "+S"},
            "money_gained": {"success": 5},
        },
        {
            "label": "Ask the yucca who did it",
            "description": "It outranks everyone and sees everything.",
            "critical_success": "A single leaf falls on a desk in Accounts. The culprit confesses, repays every lunch and buys you a new tub.",
            "success": "The yucca leans, ever so slightly, towards the thief. That's enough.",
            "mild_success": "No answer, but people saw you in a meeting with it, and the thefts pause.",
            "mild_failure": "The yucca says nothing, as is its management style.",
            "failure": "The leaf falls on you. It was your own lunch, eaten without thinking. Or so people say.",
            "critical_failure": "The yucca puts you on a plan to improve your work, for wasting its time.",
            "conditions": {
                "happened": [
                    {"event": "work_plant_promoted", "option": "congratulate_your_new_boss"}
                ]
            },
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
