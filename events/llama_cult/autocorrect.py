# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_autocorrect [llama_cult/after_llama_autocorrect.py]: apologise_to_the_man_in_the_robe on a win (in 2 to 8 days)
#   after_llama_autocorrect_badly [llama_cult/after_llama_autocorrect_badly.py]: apologise_to_the_man_in_the_robe on a loss (in 2 to 8 days)
# --- End of story links ---

# A small curse of the telephone kind.

EVENT = {
    "id": "llama_autocorrect",
    "title": "Your Phone Says Llama",
    "description": "For three days your phone has been changing words to 'llama'. 'On my way' becomes 'On my llama'. You can't prove anything, but yesterday a man in a beige robe asked how your messages were going.",
    "faction": "cult",
    "options": [
        {
            "label": "Wrestle with the settings",
            "description": "Somewhere there's a switch.",
            "critical_success": "You find a hidden menu, fix the phone and somehow double its battery life.",
            "success": "Fixed. 'Hello' means hello again.",
            "mild_success": "Mostly fixed. It still capitalises Llama.",
            "mild_failure": "You switch off one llama and two more words turn into it.",
            "failure": "The whole phone is now in a language with only one word.",
            "critical_failure": "You send 'llama' to everyone you have ever met.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Lean into it",
            "description": "Speak fluent llama. See who notices.",
            "critical_success": "Your llama messages catch on. People find you hilarious.",
            "success": "Friends enjoy it. You've never had so many replies.",
            "mild_success": "Some people laugh. One asks if you're all right.",
            "mild_failure": "An important message makes no sense to anyone.",
            "failure": "People start replying with a concerned emergency tone.",
            "critical_failure": "You tell someone you llama them very much. They take it badly.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Apologise to the man in the robe",
            "description": "For whatever it was. No need to say what.",
            "critical_success": "He forgives you so completely that your phone starts suggesting wonderful, happy words.",
            "success": "He nods. Your next message arrives exactly as typed.",
            "mild_success": "He forgives most of it. 'Goodbye' is still doubtful.",
            "mild_failure": "He isn't sure which thing you're sorry for, and waits for a list.",
            "failure": "Your apology is too elaborate. He's offended by the effort.",
            "critical_failure": "He cries, you cry, and the phone changes the words about your tears.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Put the phone in a drawer",
            "description": "A few days of peace.",
            "critical_success": "The quiet is glorious. You sleep like a stone and wake up cured of everything.",
            "success": "A calm few days. The phone behaves when it comes out.",
            "mild_success": "Peaceful, though you keep patting your pocket.",
            "mild_failure": "You miss something you'd have liked to go to.",
            "failure": "The drawer hums softly all night.",
            "critical_failure": "People assume you've joined a retreat and hold a small ceremony without you.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
