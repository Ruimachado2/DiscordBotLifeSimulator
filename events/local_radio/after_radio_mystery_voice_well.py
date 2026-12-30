# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_mystery_voice [local_radio/mystery_voice.py]: study_the_recording on a win (in 2 to 8 days)
# --- End of story links ---

# Follows radio_mystery_voice, when "study_the_recording" went well.

EVENT = {
    "id": "after_radio_mystery_voice_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "radio_mystery_voice",
        "option": "study_the_recording",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Ear of Puddle FM",
    "description": "You **studied the recording** and did yourself proud on the biscuit competition. Now Puddle FM wants your ears again: a mystery squeak has been playing all morning.",
    "options": [
        {
            "label": "Study this one too",
            "description": "Headphones, notebook, tea",
            "critical_success": "It's the third stair at the library, and you're right. The station crowns you Ear of the Year, with a cheque.",
            "success": "Correct again: a shopping trolley with one bad wheel. There's a prize.",
            "mild_success": "You're one trolley out. They give you a mug.",
            "mild_failure": "You say 'gate' with great confidence. It is not a gate.",
            "failure": "You listen so long that you hear squeaks everywhere and can't sleep.",
            "critical_failure": "You guess 'the presenter's chair', live. He is very hurt and it was his shoe.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Offer to make sounds",
            "description": "Join the programme",
            "critical_success": "Your mystery noises are so fiendish that listeners adore you and the station pays per squeak.",
            "success": "You're a hit, rustling and clinking for a modest fee.",
            "mild_success": "Your noises are good but everyone guesses 'spoon'.",
            "mild_failure": "Your rustle sounds exactly like you saying 'rustle'.",
            "failure": "You knock the microphone off and take the station off air.",
            "critical_failure": "You make a noise so dreadful that the carpet shop downstairs complains, and you pay for their fright.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Retire unbeaten",
            "description": "Quit on a high",
            "critical_success": "Your farewell call is so gracious they name a jingle after you.",
            "success": "You switch off and enjoy your reputation in peace.",
            "mild_success": "You last an hour before shouting guesses at the kettle.",
            "mild_failure": "Listeners ring to ask if you've lost your nerve.",
            "failure": "Someone else wins with the answer you muttered in the shop.",
            "critical_failure": "The station runs a feature called 'Where Is Our Ear?' outside your window.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
    ],
}
