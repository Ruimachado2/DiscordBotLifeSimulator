# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_admin_dear_the_occupier [bureaucracy/after_admin_dear_the_occupier.py]: explain_that_was_irony on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_admin_dear_the_occupier, when "explain_that_was_irony" went well.

EVENT = {
    "id": "then_admin_dear_the_occupier",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_admin_dear_the_occupier",
        "option": "explain_that_was_irony",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "He's Discovered Irony",
    "description": "Your **lesson in irony** got through to the officer from the Department of Tone, at least partly. He's back on your step, very pleased, to practise it on you. 'Lovely weather,' he says, in a downpour.",
    "options": [
        {
            "label": "Coach him",
            "description": "Start with the eyebrows.",
            "critical_success": "He masters it, weeps with pride and has you made an honorary consultant, with a fee.",
            "success": "He gets two good ones out and goes away glowing.",
            "mild_success": "He gets the words right and the face wrong.",
            "mild_failure": "He now says everything in that voice, including goodbye.",
            "failure": "He mistakes sincerity for a trick and takes notes on you.",
            "critical_failure": "He is ironic to his manager and blames your teaching.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Be entirely sincere",
            "description": "Give him nothing to work with.",
            "critical_success": "Your sincerity is so pure that he gives up irony and hands you a certificate for plain speaking.",
            "success": "He goes away a little puzzled but perfectly happy.",
            "mild_success": "He laughs politely, just in case.",
            "mild_failure": "He thinks you're a master of it and stays to learn.",
            "failure": "He calls your 'good morning' very cutting.",
            "critical_failure": "He opens a file marked Suspected Sarcasm.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Have an irony duel",
            "description": "On the step, in the rain.",
            "critical_success": "You win with a single 'oh, marvellous'. He bows and the neighbours applaud.",
            "success": "A spirited match and you part friends.",
            "mild_success": "A draw. You're both soaked.",
            "mild_failure": "You laugh first and lose.",
            "failure": "It goes on till neither of you knows what you mean.",
            "critical_failure": "He scores you down for tone and issues a penalty.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
