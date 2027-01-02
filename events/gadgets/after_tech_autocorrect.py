# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_autocorrect [gadgets/autocorrect.py]: let_it_send on a loss (in 2 to 8 days)
# May book:
#   then_tech_autocorrect [gadgets/then_tech_autocorrect.py]: bake_an_apology on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_autocorrect, when "let_it_send" went badly.

EVENT = {
    "id": "after_tech_autocorrect",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_autocorrect",
        "option": "let_it_send",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Aftermath of Honesty",
    "description": "You let your phone send what it thought you meant, and it went down badly. Now someone on the receiving end wants to meet and **talk about what you said**.",
    "options": [
        {
            "label": "Explain about the phone",
            "description": "The truth, unlikely as it is.",
            "critical_success": "Their phone has been doing it too. You bond over it for a whole afternoon.",
            "success": "They believe you and laugh until they have hiccups.",
            "mild_success": "They half believe you, and hold your phone to check.",
            "mild_failure": "They say that is exactly what somebody who meant it would say.",
            "failure": "Your phone chooses that moment to announce 'liar' out loud.",
            "critical_failure": "They think you are blaming a gadget for your own manners and tell everyone.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Bake an apology",
            "description": "A crumble says what words can't.",
            "critical_success": "The crumble is magnificent. You are forgiven before the second spoonful.",
            "success": "They accept it and things are warm again.",
            "mild_success": "They accept the crumble and are still thinking about the rest.",
            "mild_failure": "The top burns and it looks like you meant that too.",
            "failure": "You use salt for sugar. They take it as a second message.",
            "critical_failure": "The dish breaks on their step, and they take it as your final word.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stand by it",
            "description": "Say you meant every word.",
            "critical_success": "They have always wanted honesty, and you part as better friends than before.",
            "success": "They respect your nerve and you both feel clearer.",
            "mild_success": "An awkward but fair conversation.",
            "mild_failure": "They have a few honest things to say back, and have brought notes.",
            "failure": "You lose your nerve halfway and agree to help them move house one day.",
            "critical_failure": "They say 'please go', without any help from a phone.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
