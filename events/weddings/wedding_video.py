# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_borrowed_speech [weddings/borrowed_speech.py]: read_it_anyway on a loss (in 4 to 10 days)
# --- End of story links ---

# Now on Film

EVENT = {
    "id": "wed_wedding_video",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Now on Film",
    "description": "The video of that wedding has arrived, with a note: 'Thought you'd want your speech.' It runs for some time, and the groom's family have been sharing it.",
    "after": {
        "event": "wed_borrowed_speech",
        "option": "read_it_anyway",
        "outcome": "loss",
        "in_days": [
            4,
            10,
        ],
    },
    "options": [
        {
            "label": "Watch it through your fingers",
            "description": "Find out how bad it is.",
            "critical_success": "It is far funnier than it felt. You laugh until you cry, and so does everyone you show.",
            "success": "It's not as bad as you remember. Nobody's perfect.",
            "mild_success": "It's about as bad as you remember, but shorter.",
            "mild_failure": "It's worse. There's a close-up.",
            "failure": "Someone has added a slow-motion replay with violins.",
            "critical_failure": "You send it to the whole town by leaning on a button.",
            "effects": {
                "happiness": "+S",
                "stress": "-M",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
        {
            "label": "Send the couple a proper apology",
            "conduct": "honest",
            "description": "With biscuits.",
            "critical_success": "They reply that the speech was the best bit and frame your note.",
            "success": "All forgiven. You're invited round for tea.",
            "mild_success": "They accept the biscuits and say little about the rest.",
            "mild_failure": "You get their name wrong on the label.",
            "failure": "The biscuits arrive as crumbs, and they take it personally.",
            "critical_failure": "The apology is for a different wedding. You copied it from the envelope.",
            "effects": {
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Say it was your cousin",
            "description": "It was dark in there.",
            "critical_success": "Everyone believes it. Your cousin takes the bows and owes you one.",
            "success": "The story works. You feel very proud.",
            "mild_success": "Some believe it. Some saw you clearly.",
            "mild_failure": "Your name is in the printed wedding programme.",
            "failure": "Your cousin has an alibi, and a grudge.",
            "critical_failure": "You say it on camera. That video is now longer.",
            "effects": {
                "stress": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "social": "-M",
            },
        },
    ],
}
