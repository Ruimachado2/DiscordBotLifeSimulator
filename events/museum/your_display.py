# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_donate_junk [museum/donate_junk.py]: donate_the_spoon on a win (in 3 days)
# --- End of story links ---

# Your Name in a Glass Case

EVENT = {
    "id": "mus_your_display",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Your Name in a Glass Case",
    "description": "Your spoon is on show in the museum. A school visit is coming, and the museum manager wants you to stand beside it and say a few words.",
    "after": {
        "event": "mus_donate_junk",
        "option": "donate_the_spoon",
        "outcome": "win",
        "in_days": 3,
    },
    "options": [
        {
            "label": "Give an exciting talk",
            "key": "give_a_stirring_talk",
            "description": "The spoon deserves it.",
            "critical_success": "The children sit spellbound. One cries. The teacher asks if you do weddings.",
            "success": "A solid ten minutes on the spoon, with only one child wandering off.",
            "mild_success": "They listen politely until somebody spots the toilets.",
            "mild_failure": "A child asks why it matters. You have no answer.",
            "failure": "A child points out it's just a spoon. The class agrees, loudly.",
            "critical_failure": "You drop the spoon down a floor grate mid-sentence. It is never recovered.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Invent a legend",
            "conduct": "shifty",
            "description": "A spoon needs a curse.",
            "critical_success": "Your legend of the Screaming Spoon is now in the guidebook as fact.",
            "success": "The children are thrilled and slightly frightened. Perfect.",
            "mild_success": "Most of them buy it. One takes notes, suspiciously.",
            "mild_failure": "The teacher was a history student and has questions.",
            "failure": "A parent complains about nightmares.",
            "critical_failure": "The spoon rattles on cue. You did not arrange that, and you're the one who runs.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "difficulty": "hard",
            "sets": {
                "flags": [
                    "mood_inspired",
                ],
            },
        },
        {
            "label": "Hide in the gift shop",
            "description": "Let the card do the talking.",
            "critical_success": "The curator does the talk and credits you with such modesty that you're applauded anyway.",
            "success": "You wait it out among the rubbers. Lovely.",
            "mild_success": "You're found near the end and only have to wave.",
            "mild_failure": "A child finds you and announces it.",
            "failure": "You knock over the pencil tower.",
            "critical_failure": "You hide behind the postcard stand. It then falls on top of you.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-XS",
            },
        },
    ],
}
