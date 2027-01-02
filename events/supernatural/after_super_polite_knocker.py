# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_polite_knocker [supernatural/super_polite_knocker.py]: say_come_in on a win (in 2 to 8 days)
# May book:
#   then_super_polite_knocker [supernatural/then_super_polite_knocker.py]: say_it_s_not_a_good_time on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_polite_knocker, when "say_come_in" went well.

EVENT = {
    "id": "after_super_polite_knocker",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_polite_knocker",
        "option": "say_come_in",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Visitor Is Back",
    "description": "**You told your polite knocker to come in, and you both rather enjoyed it.** Tonight the three soft knocks return, and by the sound of it, it has brought a friend.",
    "options": [
        {
            "label": "Invite them both in",
            "description": "The more the merrier.",
            "critical_success": "They sit, they sigh, they wash up. The house has never felt so warm.",
            "success": "Two gentle draughts and a very restful evening.",
            "mild_success": "They're lovely guests, but one of them takes the good chair.",
            "mild_failure": "The friend is chatty, in a way you can only feel in your ears.",
            "failure": "They apologise to each other until well past midnight.",
            "critical_failure": "Word gets round, and your hall fills with polite invisible visitors queuing for the sofa.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Put out tea and biscuits",
            "description": "Do it properly.",
            "critical_success": "The biscuits go, the cups are washed and a perfect mint is left on your pillow.",
            "success": "A tea party for three, two of them invisible. It's charming.",
            "mild_success": "They only want the milk.",
            "mild_failure": "The tea goes cold while they argue about who should pour.",
            "failure": "They're too polite to take the last biscuit, all night.",
            "critical_failure": "The teapot is returned full of apologies, which stain.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say it's not a good time",
            "description": "You're in your pyjamas.",
            "critical_success": "They quite understand, and leave a note hoping you sleep well. You do.",
            "success": "A soft 'of course', and footsteps fading away.",
            "mild_success": "They leave, then knock once more to say no rush.",
            "mild_failure": "You feel so guilty that you stay up in case.",
            "failure": "They wait on the step. You can hear them waiting.",
            "critical_failure": "They're so hurt that they knock on every window to say it's fine.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
