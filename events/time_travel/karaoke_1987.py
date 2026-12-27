# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_pub_quiz_1987 [time_travel/pub_quiz_1987.py]: start_a_very_early_karaoke_night on a win (in 4 to 12 days)
# --- End of story links ---

# The song you sang early comes back to find you.

EVENT = {
    "id": "time_karaoke_1987",
    "title": "The Legend of the Dog and Duck",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "time_pub_quiz_1987",
        "option": "start_a_very_early_karaoke_night",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "description": "The local paper has a feature: 'WHO WAS THE MYSTERY SINGER OF 1987?' A retired barman remembers a stranger who did a song years before it was written, drank up, went to the loo and never came out. There's an artist's impression. It's your face, with shoulder pads.",
    "options": [
        {
            "label": "Own up and sing it again",
            "description": "One night only.",
            "critical_success": "The barman weeps, the pub roars and they unveil a small plaque by the loo door with your name on it.",
            "success": "You sing it. The barman says you haven't aged a day, and the pints are on him for the evening.",
            "mild_success": "He says it was better the first time. He still buys you a drink.",
            "mild_failure": "Your voice cracks on the high note. 'Impostor,' says a man at the bar, mildly.",
            "failure": "You've forgotten the words to your own legend. The barman takes the drawing down.",
            "critical_failure": "You go to the loo to settle your nerves, and come out in 1987 again. This time the door has turned into a cupboard.",
            "critical_failure_sets": {"place": "year_1987"},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "play_opening_night", "outcome": "win"}]},
                    "success": "You sing it with a proper actor's pause. The barman says you haven't aged a day, and the pints are on him.",
                }
            ],
        },
        {
            "label": "Sell the paper your story",
            "description": "Some of it, anyway.",
            "critical_success": "They pay handsomely and print none of the time travel, which suits everyone.",
            "success": "The paper pays a nice little fee for 'singer's child tells all'. You don't correct them.",
            "mild_success": "They pay a small fee and get your name wrong.",
            "mild_failure": "The reporter asks your date of birth, does some sums and leaves without paying.",
            "failure": "They run it as 'local oddball claims to be old'. No fee.",
            "critical_failure": "They want the shoulder pads back as evidence. You haven't got them, and they bill you for the photographer.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Keep your head down",
            "description": "It wasn't you. It was a long time ago.",
            "critical_success": "The mystery grows. It's the loveliest thing to have and tell nobody.",
            "success": "Nobody makes the connection. You hum it in the shower, smugly.",
            "mild_success": "Only the milkman gives you a long look.",
            "mild_failure": "A man at the bus stop keeps asking if you do requests.",
            "failure": "Someone recognises the face and follows you round the supermarket, singing.",
            "critical_failure": "The paper offers a reward and your own neighbour claims it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
