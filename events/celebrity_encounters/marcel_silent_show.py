# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_mime_chip_shop [celebrity_encounters/mime_chip_shop.py]: translate_for_him, mime_back_at_him on a win (in 5 to 15 days)
# --- End of story links ---

EVENT = {
    "id": "celeb_marcel_silent_show",
    "title": "An Invitation With No Words",
    "description": "An envelope arrives with nothing written on it and nothing inside. You know at once who it's from. Marcel Pompadour, the mime, has not forgotten the chip shop. In his show tonight there is a single chair on stage with a portion of chips on it.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": [
        {
            "event": "celeb_mime_chip_shop",
            "option": "translate_for_him",
            "in_days": [5, 15],
            "outcome": "win",
        },
        {
            "event": "celeb_mime_chip_shop",
            "option": "mime_back_at_him",
            "in_days": [5, 15],
            "outcome": "win",
        },
    ],
    "options": [
        {
            "label": "Take the chair on stage",
            "description": "It's only a chair. In front of eight hundred people.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "critical_failure": "You eat the chips. The whole second half of the show was about them.",
            "failure": "You say 'hello' out of nerves. Marcel clutches his heart and has to sit down.",
            "mild_failure": "You miss the imaginary chair he offers and fall past the real one.",
            "mild_success": "You do as he mimes, a beat late, and the audience is charmed.",
            "success": "Together you act out the great sausage order. The theatre is on its feet without a sound.",
            "critical_success": "Marcel bows to you. To you. Newspapers say the silence afterwards lasted a full minute.",
        },
        {
            "label": "Clap silently from your seat",
            "key": "clap_silently_from_the_stalls",
            "description": "Wave your hands. The quiet sort of clapping.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "Your stomach rumbles through the most delicate part of the evening.",
            "failure": "You clap out loud by mistake. A hundred people turn and mime outrage.",
            "mild_failure": "You can't see round a pillar, and spend the night watching Marcel's left elbow.",
            "mild_success": "A gentle, puzzling, rather lovely evening.",
            "success": "You wave your hands with everyone else and leave feeling completely calm.",
            "critical_success": "He finds you in the dark and mimes a chip, just for you. You keep it.",
        },
        {
            "label": "Go to the stage door with a real sausage",
            "description": "Say it with pork.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "The doorman mistakes the sausage for a threat.",
            "failure": "Marcel mimes that he has gone vegetarian since you last met.",
            "mild_failure": "You wait in the rain until the sausage is cold and Marcel has left by the front.",
            "mild_success": "He accepts the sausage and mimes that it's nearly warm.",
            "success": "He holds it to his chest and mimes your whole first meeting. You both cry a bit, quietly.",
            "critical_success": "You share it on the step, without a word, and it's the best conversation you've had all year.",
        },
    ],
}
