# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_silent_crisps [inventions/silent_crisps.py]: give_them_to_a_library on a big win (in 4 to 10 days)
# --- End of story links ---

# The Silent Supper

EVENT = {
    "id": "invent_silent_supper",
    "title": "The Silent Supper",
    "description": "A card has arrived on thick paper, unsigned. Your silent crisps were noted at the quiet meeting. You are invited to cater the librarians' annual supper. Soft shoes, please.",
    "after": {
        "event": "invent_silent_crisps",
        "option": "give_them_to_a_library",
        "outcome": "big_win",
        "in_days": [
            4,
            10,
        ],
    },
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "conditions": {
        "flags": ["-wanted_librarians"],
    },
    "options": [
        {
            "label": "Cater the whole thing",
            "description": "Silent crisps, silent dip.",
            "critical_success": "Not a sound all night. At the end they applaud without touching their hands together, and pay you handsomely.",
            "success": "A very quiet success. An envelope is slid across the table.",
            "mild_success": "One crisp clicks. Everyone pretends not to have heard.",
            "mild_failure": "The dip makes a small noise. You're looked at.",
            "failure": "You drop a tray. The silence afterwards is somehow even quieter.",
            "critical_failure": "A normal crisp got in the bag. It's like a gunshot. You're billed for everyone's nerves.",
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Make conversation",
            "description": "Very, very quietly.",
            "critical_success": "You whisper so well that they make you an honorary quiet person, with a badge.",
            "success": "You learn a great deal about everyone, all in murmurs.",
            "mild_success": "You catch every third word and nod at the others.",
            "mild_failure": "You sneeze during the toast.",
            "failure": "Your stomach makes a loud noise.",
            "critical_failure": "You tell a joke and somebody laughs out loud. They're never forgiven, and neither are you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Send the crisps and stay home",
            "description": "Let the snacks speak.",
            "critical_success": "A parcel comes back with a book you've always wanted and a note: 'Thank you for not attending so beautifully.'",
            "success": "You get a thank-you card with nothing written in it, their highest praise.",
            "mild_success": "The crisps are a hit. You're barely mentioned.",
            "mild_failure": "The box arrives a day late.",
            "failure": "The box arrives crushed, which is no quieter.",
            "critical_failure": "The courier delivers it to a drum club.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
        },
    ],
}
