# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_llama_autocorrect [llama_cult/after_llama_autocorrect.py]: write_it_with_him on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_llama_autocorrect, when "write_it_with_him" went well.

EVENT = {
    "id": "then_llama_autocorrect",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_llama_autocorrect",
        "option": "write_it_with_him",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Apology Desk",
    "description": "Thanks to you, the man in the beige robe got his apology accepted. He has told the others, and **three more robes with blank paper** are waiting.",
    "options": [
        {
            "label": "Help all three",
            "description": "One at a time",
            "critical_success": "All three are forgiven by supper, and they leave you a plain little envelope with quite a lot in it.",
            "success": "Three apologies, three successes and a tray of flapjacks.",
            "mild_success": "Two go well. One is still being discussed.",
            "mild_failure": "You write 'sorry' so often that it stops looking like a word.",
            "failure": "You give one of them the wrong letter.",
            "critical_failure": "All three letters insult the same person, and it takes all week to sort out.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give them a template",
            "description": "Fill in the blank",
            "critical_success": "Your template is so simple and sweet that the whole flock adopts it and calls you blessed.",
            "success": "They fill in the blanks and go away happy.",
            "mild_success": "It works, if nobody reads two of them side by side.",
            "mild_failure": "One forgets to fill in the blank.",
            "failure": "One fills in the blank with 'llama'.",
            "critical_failure": "The template goes round the whole town with your name at the bottom.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Put up your feet instead",
            "description": "Let them find their own words",
            "critical_success": "They write the loveliest things without you, and bring you cake for your wisdom in saying nothing.",
            "success": "They manage. You have a quiet afternoon.",
            "mild_success": "They manage, after a great deal of sighing.",
            "mild_failure": "They read every draft to you through the window.",
            "failure": "They write three apologies to you, for bothering you.",
            "critical_failure": "They take it that you're cross, and hum about it until dusk.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
