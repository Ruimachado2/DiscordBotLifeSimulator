# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_hula_hoop_record [fitness/hula_hoop_record.py]: enter_the_hoop_off on a win (in 6 to 16 days)
# --- End of story links ---

EVENT = {
    "id": "fitness_pat_comes_calling",
    "title": "Pat Would Like a Word",
    "description": "Pat from the Hoop-Off, hooping since well before 1998, is on your doorstep with two hoops and a flask. 'I've not been able to stop thinking about your hips,' she says, loudly enough for the whole street.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "fitness_hula_hoop_record",
        "option": "enter_the_hoop_off",
        "in_days": [6, 16],
        "outcome": "win",
    },
    "options": [
        {
            "label": "Train with her in the drive",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "critical_failure": "Pat's training involves a weighted hoop from a tractor tyre. You go down like a skittle.",
            "failure": "You pull something on the fourth minute. Pat carries on round you.",
            "mild_failure": "You can't hoop and listen to her 1998 story at once, and the story wins.",
            "mild_success": "A sweaty hour. She corrects your knees and shares the flask.",
            "success": "She teaches you the secret, which is to think about shopping. You hoop for half an hour.",
            "critical_success": "You hoop side by side until the street lights come on. 'There's my successor,' says Pat, and means it.",
        },
        {
            "label": "Challenge her to a private rematch",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "fitness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S", "health": "-S"},
            "critical_failure": "Your hoop flies over the hedge and takes a gnome's head with it. Pat doesn't stop.",
            "failure": "Pat lasts fifty minutes. You last six.",
            "mild_failure": "A draw is impossible, says Pat, and gives herself the win.",
            "mild_success": "She wins by a minute and admits it was the closest since 1998.",
            "success": "You outlast her. She sits on the kerb, looking oddly relieved, and pours you a tea.",
            "critical_success": "You outlast her by ten minutes. Pat presents you with the 1998 hoop, wrapped in a tea towel.",
        },
        {
            "label": "Put the kettle on and hear about 1998",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "The story starts in 1971 to give it context. She stays the night.",
            "failure": "You ask who came second in 1998. It was her sister. They don't speak.",
            "mild_failure": "You nod off during the semi-final and she notices.",
            "mild_success": "A long chat, a lot of tea and several photographs of hoops.",
            "success": "A lovely afternoon. She hasn't had a visitor interested in it for years.",
            "critical_success": "She shows you the cutting from the local paper and lets you hold it. You've made a friend.",
        },
        {
            "label": "Say you've retired from hooping",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "Pat tells the leisure centre you ran scared. There's a poster.",
            "failure": "She looks so disappointed that you feel it for a week.",
            "mild_failure": "She leaves a hoop on your doorstep, just in case, every morning.",
            "mild_success": "She nods and says they all say that.",
            "success": "'Quit while you're ahead,' says Pat. 'Wish somebody'd told me.' She goes home cheerful.",
            "critical_success": "She shakes your hand as one retired athlete to another and leaves you the flask.",
        },
    ],
}
