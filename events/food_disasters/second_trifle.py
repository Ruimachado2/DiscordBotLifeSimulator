# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_cursed_trifle [food_disasters/cursed_trifle.py]: follow_it_exactly on a win (in 8 to 20 days)
# --- End of story links ---

# After the glowing trifle, the family expects it again.

EVENT = {
    "id": "food_second_trifle",
    "title": "They Want the Trifle Again",
    "once": True,
    "after": {
        "event": "food_cursed_trifle",
        "option": "follow_it_exactly",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "description": "Word of the glowing trifle has travelled. Aunt Pam has rung three times. A cousin you have never met wants one for a christening. You look at the envelope marked DO NOT MAKE. Underneath, in fresh purple ink, it now says: ESPECIALLY NOT TWICE.",
    "options": [
        {
            "label": "Make it again, chanting and all",
            "description": "What could ink possibly know?",
            "critical_success": "It glows brighter than before. The baby is christened, and speaks, to say thank you.",
            "success": "It works again. Tears, hugs and a queue for seconds.",
            "mild_success": "It glows, faintly, and your voice stays in the chanting key until Tuesday.",
            "mild_failure": "The custard sets with Mildred's face in it, looking disappointed.",
            "failure": "It rains frogs at the christening. The vicar has seen worse.",
            "critical_failure": "The trifle chants back, and louder, and will not stop.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Teach Aunt Pam to make it",
            "description": "Let it be her problem.",
            "critical_success": "She takes to it like a natural and the family trifle is safe for another generation. She names a dish after you.",
            "success": "She manages it. You eat a bowl with your feet up.",
            "mild_success": "She skips the chanting. It's only a nice trifle.",
            "mild_failure": "You argue about pronunciation all afternoon.",
            "failure": "She chants it wrong. Newts, mostly in your house, for some reason.",
            "critical_failure": "Mildred appears, sees what you've done and follows you home.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Burn the envelope",
            "description": "Twice is plenty.",
            "critical_success": "The smoke smells of custard and spells 'thank you'. You feel lighter than you have in years.",
            "success": "It burns with a small purple flame and that's that.",
            "mild_success": "It burns. Aunt Pam is not speaking to you for a bit.",
            "mild_failure": "It won't light. You put it back in the attic and hear humming.",
            "failure": "The smoke alarm sings the chant.",
            "critical_failure": "The envelope reappears in your fridge, damp and cross.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
        },
        {
            "label": "Say you only make it once a century",
            "description": "It's tradition. You've just started it.",
            "critical_success": "The family are deeply impressed and put it in the calendar, a hundred years out.",
            "success": "They accept this. Pam brings a crumble.",
            "mild_success": "They grumble, but respect the rules.",
            "mild_failure": "Pam finds the recipe in your drawer.",
            "failure": "Grandad says he'll wait, and stays on your sofa to do it.",
            "critical_failure": "The cousin turns up anyway, with the baby and forty guests.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"stress": 30},
        },
    ],
}
