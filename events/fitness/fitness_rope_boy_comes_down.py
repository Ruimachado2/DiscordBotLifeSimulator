# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_endless_rope [fitness/endless_rope.py]: ask_the_1987_boy_to_come_down on a win (in 60 to 120 days)
# --- End of story links ---

# The Boy at the Top of the Rope
# Years after asking the 1987 boy to come down, he does.

EVENT = {
    "id": "fitness_rope_boy_comes_down",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "fitness_endless_rope",
        "option": "ask_the_1987_boy_to_come_down",
        "outcome": "win",
        "in_days": [60, 120],
    },
    "title": "He's Coming Down",
    "description": "This year's Christmas card from the dark above the sports hall says only: 'You did ask.'\n\nThe school caretaker rings an hour later. There is a boy at the bottom of the rope. He is still thirteen, and he's asking for you.",
    "options": [
        {
            "label": "Show him round the present",
            "description": "Start with the phones.",
            "critical_success": "He takes to the modern world with joy, and tells the local paper you're the only one who ever thought to ask.",
            "success": "Chips, a bus ride and a very long explanation of the internet. He has a lovely day.",
            "mild_success": "He finds it all a bit loud but likes the crisps.",
            "mild_failure": "He is upset about what has happened to his favourite chocolate bar.",
            "failure": "He shows everyone a dance from 1987 and expects you to know it.",
            "critical_failure": "He sees the news, says 'no thank you' and tries to take you back up with him.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Find his family",
            "description": "Somebody has been saving his tea.",
            "critical_success": "His mum opens the door, says 'there you are' and puts the kettle on as if it's been an hour.",
            "success": "It takes all day, but the reunion is perfect and you're sent home with a cake.",
            "mild_success": "They've moved, but a kind neighbour takes him in until they're back.",
            "mild_failure": "The only clue is a cousin who thinks it's a trick to get money.",
            "failure": "You knock on forty wrong doors in the rain.",
            "critical_failure": "The family say he still owes his brother for a cassette.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask what's up there",
            "description": "You always wondered.",
            "critical_success": "He tells you in a whisper. You never repeat it, but you've been calm ever since.",
            "success": "'Mostly lost shuttlecocks,' he says, and gives you one for luck.",
            "mild_success": "He shrugs. 'Bit dusty.'",
            "mild_failure": "He won't say until he's had something to eat, and he eats everything.",
            "failure": "He makes you climb to find out. You get a third of the way.",
            "critical_failure": "He tells you everything, very slowly, in the order it happened. The evening feels thirty years long.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
