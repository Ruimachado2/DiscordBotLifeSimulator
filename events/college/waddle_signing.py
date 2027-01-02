# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   college_cursed_dissertation [college/cursed_dissertation.py]: sell_the_duck_chapters_to_a_publisher on a win (in 8 to 20 days)
# --- End of story links ---

# The duck chapters you sold (college_cursed_dissertation) are a book now.

EVENT = {
    "id": "college_waddle_signing",
    "title": "Professor Waddle: The Book Signing",
    "description": "People have heard about those duck chapters, and now they're a real book. There's a queue round the block for the first day of sales of Professor Waddle, and they want the author.\n\nSo does your laptop, which has sent a message: 'I'M COMING TOO.'",
    "stages": [
        "young_adult",
        "adult",
    ],
    "once": True,
    "after": {
        "event": "college_cursed_dissertation",
        "option": "sell_the_duck_chapters_to_a_publisher",
        "outcome": "win",
        "in_days": [
            8,
            20,
        ],
    },
    "options": [
        {
            "label": "Sign every copy yourself",
            "description": "Your name's on the cover.",
            "critical_success": "You sign six hundred copies and the publisher asks for a second book, and pays you so much in advance that you have to sit down.",
            "success": "A lovely evening and a very nice payment from book sales.",
            "mild_success": "You sell a fair few, mostly to people who thought it was about ducks. It is.",
            "mild_failure": "Your pen runs out at copy nine and so does the crowd's patience.",
            "failure": "A reader asks what happens to Waddle in chapter six. You have not read chapter six.",
            "critical_failure": "The laptop announces from your bag that you wrote three hundred words.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Share the stage with the laptop",
            "conduct": "honest",
            "description": "Credit where it's due.",
            "critical_success": "The laptop reads aloud in a gentle voice and the room cries. A second book is agreed on the spot, and you'll share the money equally.",
            "success": "A warm, strange evening. The laptop seems happy at last.",
            "mild_success": "The laptop only reads the footnotes. People are polite.",
            "mild_failure": "The laptop's battery dies mid-chapter and you have to do a voice.",
            "failure": "It gets stage fright and crashes to a blue screen.",
            "critical_failure": "It tells the crowd you tried to delete it. There are boos.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Send a duck in your place",
            "description": "Nobody has seen your face.",
            "critical_success": "The duck is magnificent. It signs with its foot and wins a small literary prize.",
            "success": "The duck does fine. You stay in with a film.",
            "mild_success": "The duck does ten copies and wanders off to the party snacks.",
            "mild_failure": "The duck bites a critic.",
            "failure": "The duck refuses to leave the shop window.",
            "critical_failure": "The duck claims the whole thing was its idea, and has a lawyer.",
            "effects": {
                "stress": "-M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
}
