# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_upside_down_stamp [post_office/upside_down_stamp.py]: start_a_collection on a win (in 5 to 14 days)
# May book:
#   post_stamp_talk [post_office/stamp_talk.py]: show_them_your_album on a big win (in 4 to 12 days)
# --- End of story links ---

# The Stamp Society

EVENT = {
    "id": "post_stamp_society",
    "after": {
        "event": "post_upside_down_stamp",
        "option": "start_a_collection",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "once": True,
    "title": "The Little Perforations Society",
    "description": "A card in very neat writing: the Little Perforations Society has heard about your album. They meet above the chemist, in silence, with tweezers.",
    "options": [
        {
            "label": "Show them your album",
            "description": "Chin up.",
            "critical_success": "The chairman has to sit down. You're elected on the spot and a member buys a spare for a startling sum.",
            "success": "Polite murmurs and one gasp. You're in.",
            "mild_success": "They admire the pages, if not what's on them.",
            "mild_failure": "Someone points out that you've stuck your stamps in with the wrong kind of paper.",
            "failure": "A member breathes out and your album goes everywhere.",
            "critical_failure": "Your best stamp is declared a sticker, and you pay the examination fee.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "intelligence": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Swap duplicates",
            "description": "Everyone's got too many of something.",
            "critical_success": "You trade a ripped flower for a stamp with a goose king on it, and nobody else notices what it's worth. A dealer does.",
            "success": "Good swaps, fairly done.",
            "mild_success": "You come away with the same stamp you gave.",
            "mild_failure": "You swap your favourite by accident.",
            "failure": "You're caught licking one.",
            "critical_failure": "A swap turns into a feud that will outlive you all.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Stay home with your tweezers",
            "description": "Collecting is a private thing.",
            "critical_success": "In the quiet you spot a flaw worth a fortune on a perfectly ordinary second class.",
            "success": "A lovely, still evening of little squares.",
            "mild_success": "You sort by colour, then doubt yourself.",
            "mild_failure": "You sneeze at a vital moment.",
            "failure": "The society sends a second card, firmer.",
            "critical_failure": "The window is open. So long, album.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
