# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   net_next_week_arrives [internet_fame/next_week_arrives.py]: any option except block_them (in 7 days)
# --- End of story links ---

# Comments From Next Week

EVENT = {
    "id": "net_future_comments",
    "title": "Comments From Next Week",
    "description": (
        "Someone has started commenting on all your posts. Their comments "
        "are dated next week. They keep saying things like 'good luck "
        "on Thursday' and 'shame about the trifle'.\n\n"
        "Their username is your name, followed by the word 'later'."
    ),
    "options": [
        {
            "label": "Ask them for lottery numbers",
            "description": "Obviously.",
            "critical_success": "They send six numbers. Four of them come up. Your future self replies 'you're welcome, we needed that'.",
            "success": "They give you a tip about a horse called Tuesday Jumper. It wins. You're a little richer.",
            "mild_success": "They send numbers. Two come up. Enough for a takeaway.",
            "mild_failure": "They reply 'nice try'. Your future self seems smug about it.",
            "failure": "They send numbers. None come up. They reply 'oh, wait, wrong week'.",
            "critical_failure": "You bet every penny you have on their tip. It loses. They reply, 'Oh no. Oh, I remember this. Sorry.'",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "critical_success_effects": {"money": "+XL"},
            "failure_effects": {"stress": 15},
            "money_gained": {"mild_success": "+XS", "success": "+M"},
            "critical_failure_effects": {"happiness": -30, "money": "=0"},
        },
        {
            "label": "Ask about the trifle",
            "description": "What happens to the trifle?",
            "critical_success": "They warn you in detail. You avoid the trifle disaster, and a man named Graham is spared great embarrassment. He'll never know.",
            "success": "They tell you not to carry the trifle up the stairs. You don't. Something terrible is avoided.",
            "mild_success": "They tell you 'don't'. Don't what? You avoid all trifles to be safe.",
            "mild_failure": "They refuse to say. They only post a single sad trifle emoji.",
            "failure": "Asking about the trifle causes the trifle. You drop it at the exact moment you read the reply.",
            "critical_failure": "The trifle incident happens a week early, live, at a wedding. The comments from the future just say 'I KNEW IT'.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Block them",
            "description": "Nobody needs spoilers for their own life.",
            "critical_success": "You block them and live a week of beautiful surprises. Including a lovely one on Thursday.",
            "success": "Blocked. The week is a mystery again, as it should be.",
            "mild_success": "Blocked, though they comment once more: 'Fair. I'd have done the same.'",
            "mild_failure": "They make a new account: your name followed by 'even later'.",
            "failure": "You can't block yourself, the app says. That's not allowed.",
            "critical_failure": "They block you first. From your own future. You don't know what that means and it frightens you.",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Reply with advice for them",
            "description": "Two can play at that.",
            "critical_success": "You tell them to be kinder to themselves. They reply: 'Thanks. I needed that. See you soon.' You both feel better.",
            "success": "A lovely chat with your future self. They seem nice. They say you'll be fine.",
            "mild_success": "They seem grateful, though they say you'll forget it all by Wednesday.",
            "mild_failure": "Your advice is about hair. They reply that you shouldn't. You do anyway.",
            "failure": "Your future self says your advice is the reason everything goes wrong. No pressure.",
            "critical_failure": "You end up arguing with yourself for six hours in the comments. You lose, somehow, both times.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"gloom": "-2"},
        },
    ],
}
