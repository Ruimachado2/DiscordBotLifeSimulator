# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wed_speaker_for_hire [weddings/speaker_for_hire.py]: read_it_anyway on a big win (in 3 days)
#   wed_wedding_video [weddings/wedding_video.py]: read_it_anyway on a loss (in 4 to 10 days)
# --- End of story links ---

# The Borrowed Speech

EVENT = {
    "id": "wed_borrowed_speech",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Borrowed Speech",
    "description": "The best man has lost his voice and pressed a damp envelope into your hand. The speech inside is for a different wedding. The groom is looking at you expectantly.",
    "options": [
        {
            "label": "Read it anyway",
            "description": "Swap the names as you go.",
            "critical_success": "It fits perfectly. Two aunts sob, the groom hugs you and somebody asks for a signed copy.",
            "success": "You swap every name without a stumble. The applause is warm and long.",
            "mild_success": "You get one name wrong, but it's near enough. People clap politely.",
            "mild_failure": "You call the bride 'Susan' twice. She is not Susan, and the clapping is thin.",
            "failure": "You thank everyone for coming to Darren's retirement. The room goes very quiet.",
            "critical_failure": "Page two is all about the groom's ex. You read every word before you notice.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_borrowed_speech",
                                "option": "read_it_anyway",
                                "outcome": "loss",
                            },
                        ],
                    },
                    "success": "You've had a speech go wrong before, so you check every name twice. Not one mistake, and the applause is long.",
                    "failure": "You check every name twice and still thank everyone for coming to Darren's retirement.",
                },
            ],
        },
        {
            "label": "Speak from the heart",
            "description": "You have met them once.",
            "critical_success": "You talk about love for four minutes and even the caterers stop to listen. You feel unstoppable.",
            "success": "Your honest little speech goes down beautifully.",
            "mild_success": "You say 'they're both very tall' with real feeling. It mostly works.",
            "mild_failure": "You run out of things after twenty seconds and toast the chairs.",
            "failure": "You begin crying about something else entirely and cannot stop.",
            "critical_failure_effects": {"social": -35, "stress": 30},
            "critical_failure": "You announce a baby. There is no baby. There are now a lot of questions.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "critical_success_sets": {"flags": ["mood_inspired"]},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wed_wedding_video"}]},
                    "success": "Having seen yourself on film, you keep it short and true. Your honest "
                    "little speech goes down beautifully.",
                    "failure": "Somebody at the back has seen that video and is already filming. You start "
                    "crying and cannot stop.",
                }
            ],
        },
        {
            "label": "Propose a very short toast",
            "description": "Six words and sit down.",
            "critical_success": "'To them. May the bins behave.' It's quoted all evening.",
            "success": "Short, clear and on time. The room loves you for it.",
            "mild_success": "A decent toast, though a few were hoping for more.",
            "mild_failure": "Your glass is empty when you raise it. People notice.",
            "failure": "You clink so hard the glass shatters over the top table.",
            "critical_failure": "You knock the microphone into the trifle, and now the trifle is very loud.",
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_team_name",
                                "option": "a_dreadful_pun",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You finish on the pun from the quiz. The room loves you for it.",
                    "mild_success": "You try the pun from the quiz. A decent toast, with a groan.",
                },
            ],
        },
        {
            "label": "Sing it instead",
            "description": "You've kept a crowd listening before.",
            "critical_success": "Everyone goes wild for your sung version of a stranger's speech. Nobody notices the names.",
            "success": "You sing it like a big love song, and everyone loves it.",
            "mild_success": "The chorus carries you over the awkward bit.",
            "mild_failure": "You can't find a rhyme for the bride's name.",
            "failure": "You sing your highest note on the part about the groom's ex.",
            "critical_failure": "The marquee empties into the rain, as audiences sometimes do.",
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "happiness": "-M",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "pub_microphone",
                        "option": "belt_out_a_power_ballad",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
