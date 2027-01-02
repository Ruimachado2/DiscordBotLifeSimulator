# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_sock_thief [supernatural/super_sock_thief.py]: leave_a_thank_you_note on a win (in 4 to 14 days)
# --- End of story links ---

# The Sock Collector replies to the thank-you note.

EVENT = {
    "id": "super_socks_darned",
    "title": "Mended Socks",
    "description": "The Sock Collector has been busy since your thank-you note. Every sock with a hole in it has been mended, in bright orange. There is a new note: 'You were nice. Do you have anything else that needs sorting?'",
    "once": True,
    "after": {
        "event": "super_sock_thief",
        "option": "leave_a_thank_you_note",
        "outcome": "win",
        "in_days": [4, 14],
    },
    "options": [
        {
            "label": "Leave it the paperwork",
            "description": "The whole drawer of it.",
            "critical_success": "By morning every bill, form and receipt is filed by colour. There's a tax rebate on top with an arrow pointing at it.",
            "success": "The paperwork is sorted. You can find things. It's unnerving and wonderful.",
            "mild_success": "Half of it is sorted by colour, which helps less than you'd think.",
            "mild_failure": "It's darned your bank statements together.",
            "failure": "It's filed everything under 'S' for sorted.",
            "critical_failure": "It's paired every document with another and thrown away the odd ones.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-L",
                "money": "+S",
            },
        },
        {
            "label": "Ask it to sort your life out",
            "description": "Might as well aim high.",
            "critical_success": "You wake to a neat plan on the pillow. Step one is 'ring your mum'. After that, everything gets easier.",
            "success": "A short list appears: sleep, water, that phone call. It's right.",
            "mild_success": "The note says 'start with the socks'. Fair.",
            "mild_failure": "The note says 'no' and, underneath, 'sorry'.",
            "failure": "It rearranges your shoes by guilt.",
            "critical_failure": "It sorts your friends into pairs and leaves you as the odd one.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "critical_failure_effects": {"happiness": -30, "social": -20},
        },
        {
            "label": "Make it a present",
            "description": "A very small thimble.",
            "critical_success": "The thimble vanishes with a tiny gasp. From then on, nothing you own stays torn overnight.",
            "success": "A note says 'Oh!' and then a second note says 'Oh.' again, fondly.",
            "mild_success": "It takes the thimble and leaves a button.",
            "mild_failure": "The thimble comes back. Wrong size.",
            "failure": "It's offended. All your mended socks get their holes back.",
            "critical_failure": "It stitches your slippers to the floor.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
        },
        {
            "label": "Say that's plenty, thanks",
            "description": "Don't ask too much of something you can't see.",
            "critical_success": "'Quite right,' says the note, and leaves you one perfect pair, never to be separated.",
            "success": "A small note: 'As you like.' The socks stay paired.",
            "mild_success": "'Suit yourself,' says the note, a touch stiffly.",
            "mild_failure": "One orange sock goes missing in protest.",
            "failure": "Every left sock goes missing.",
            "critical_failure": "Your socks are all returned to the state in which they were found. All over the floor.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
