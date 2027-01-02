# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_autocorrect [llama_cult/autocorrect.py]: apologise_to_the_man_in_the_robe on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_autocorrect, when "apologise_to_the_man_in_the_robe" went badly.

EVENT = {
    "id": "after_llama_autocorrect_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_autocorrect",
        "option": "apologise_to_the_man_in_the_robe",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Form of Apology",
    "description": "Your **apology to the man in the robe** did not go as well as you'd hoped. A leaflet has arrived, called 'Saying Sorry: A Gentle Practice Class', with a time written on it.",
    "options": [
        {
            "label": "Go to the class",
            "key": "attend_the_refresher",
            "description": "Cushions and biscuits provided",
            "critical_success": "Your practice apology is so humble that the room sighs. Your phone says exactly what you type from then on.",
            "success": "You learn the small sorry, deliver it and get your words back.",
            "mild_success": "Your phone improves, apart from 'yes'.",
            "mild_failure": "You're asked to take the class for another year.",
            "failure": "You clap at the end of someone else's sorry. Nobody claps.",
            "critical_failure": "You boast that you're getting good at humility. The autocorrect now does your emails.",
            "effects": {"intelligence": "+XS", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Post a plain note",
            "description": "Three words, nothing fancy",
            "critical_success": "'Sorry. No llamas.' It's the finest apology they've had all year, and a jar of jam arrives.",
            "success": "A short note, humbly received. The messages behave.",
            "mild_success": "It's accepted with one small correction in pencil.",
            "mild_failure": "They write back asking what you meant by 'no'.",
            "failure": "Your own note autocorrects as you write it.",
            "critical_failure": "You use nice paper. It is returned, with sorrow, for showing off.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Give up the phone",
            "description": "Use your actual mouth",
            "critical_success": "Without it you have the best conversations of your life and never miss a thing.",
            "success": "A quiet, pleasant spell. Nobody can change your words.",
            "mild_success": "It's peaceful, if you like getting lost.",
            "mild_failure": "A man in a robe offers to take your messages for you, by hand, slowly.",
            "failure": "You miss something important and only hear by leaflet.",
            "critical_failure": "You find yourself saying 'llama' out loud where you meant 'hello'.",
            "effects": {"health": "+XS", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
