# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   date_beryl_in_trouble [dating_disasters/beryl_in_trouble.py]: reply_in_morse_code, let_her_down_gently on a win (in 8 to 20 days)
# --- End of story links ---

# Matched With a Lighthouse

EVENT = {
    "id": "date_lighthouse_match",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Matched With a Lighthouse",
    "description": (
        "Your dating app has matched you with Beryl, 34 metres, 'tall, "
        "bright, loves long walks on the beach (watching them)'.\n\n"
        "Beryl is a lighthouse. She has sent you a message in Morse code. "
        "It took the whole night to arrive and it just says 'hi :)'."
    ),
    "options": [
        {
            "label": "Climb up for a candlelit dinner",
            "description": "All 312 steps. She's worth it.",
            "critical_success": "Dinner at the top is magical. Beryl introduces you to her keeper, who is gorgeous and lonely. You start dating, with Beryl's blessing.",
            "success": "You reach the top and the view is stunning. The keeper laughs at your story and asks you out. You start dating. Beryl is happy for you.",
            "mild_success": "You make it to the top, wheezing. The keeper brings you a cup of tea and asks to see you again, somewhere with a lift.",
            "mild_failure": "You make it halfway and sit on step 156 for an hour. Beryl flashes at you sympathetically.",
            "failure": "You slip on step 300 and bounce all the way down. Beryl watches the whole thing. She's very cheerful about it.",
            "critical_failure": "You lean out to wave at a ship and fall off the top of a lighthouse on a second date.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "sets": {"partner": "dating"},
            "deadly": "Fell off a lighthouse on a second date",
        },
        {
            "label": "Reply in Morse code",
            "description": "Torch. Window. Romance.",
            "critical_success": "Your flashes are so beautiful that ships stop to read them. A sailor who saw them all rows to your door with flowers. You start dating.",
            "success": "You flash back all night. A fisherman reading along thinks it's for him and asks you out. He's lovely. You start dating.",
            "mild_success": "Your Morse is clumsy, but a coastguard decodes it, finds it charming and asks you for a drink.",
            "mild_failure": "You accidentally flash 'SOS'. A lifeboat arrives. They are not amused.",
            "failure": "You spell out something very rude by mistake. Beryl unmatches you. So does the whole coast.",
            "critical_failure": "Your torch guides an oil tanker straight onto the beach. It's still there. It's a tourist attraction now, named after you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Let her down gently",
            "description": "'It's not you, it's your foundations.'",
            "critical_success": "Beryl takes it beautifully and sets you up with her cousin's keeper. Your inbox lights up. Literally.",
            "success": "Beryl understands. She flashes once, warmly, and you stay friends.",
            "mild_success": "Beryl is fine about it, but she's a bit dimmer for a week.",
            "mild_failure": "Beryl sulks and switches off. Three boats get lost. The council writes to you.",
            "failure": "Beryl shines directly into your bedroom every night at 2 a.m. for a month.",
            "critical_failure": "Beryl tells every lighthouse in Britain about you. You are now banned from the entire coast.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "standing": {"mild_failure": {"council": "-1"}},
        },
        {
            "label": "Delete the app and go outside",
            "description": "Enough technology. Meet a human.",
            "critical_success": "You go for a walk on the beach and meet someone who is also running from a lighthouse. You get on brilliantly.",
            "success": "A lovely afternoon outside clears your head. You feel much better about everything.",
            "mild_success": "You go outside. It's raining. Still, it's nice not to be flirting with a building.",
            "mild_failure": "You go outside and the first thing you see is a phone mast winking at you.",
            "failure": "You reinstall the app by teatime. There's a new match: a windmill called Gordon.",
            "critical_failure": "You go outside, trip over a buoy and end up on a fishing boat for a week. Beryl watches you leave.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "fitness": "+S"},
        },
    ],
}
