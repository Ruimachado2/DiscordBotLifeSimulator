# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   college_graduation_goose [college/graduation_goose.py]: let_the_goose_have_it (in 6 to 18 days)
# --- End of story links ---

# The goose that kept your degree scroll (college_graduation_goose) is using it.

EVENT = {
    "id": "college_goose_graduate",
    "faction": "geese",
    "title": "Dr Goose Will See You Now",
    "description": "There's a new business in town that gives expert advice. The brass sign by the door says 'H. GOOSE, BA (HONS)', which means he has a degree. In the window, framed, is a slightly wet degree certificate with your name crossed out in mud.",
    "stages": [
        "young_adult",
        "adult",
    ],
    "once": True,
    "after": {
        "event": "college_graduation_goose",
        "option": "let_the_goose_have_it",
        "in_days": [
            6,
            18,
        ],
    },
    "options": [
        {
            "label": "Politely ask for your degree back",
            "key": "ask_for_your_scroll_back_politely",
            "description": "It has your name on. It did have.",
            "critical_success": "He hands it back with a small bow and offers you a partnership's share of the takings. He has been doing very well.",
            "success": "He returns it, keeping only the ribbon.",
            "mild_success": "He lets you take a photocopy.",
            "mild_failure": "He offers to sell it to you, a little payment at a time.",
            "failure": "He hisses, and two more geese come out from reception.",
            "critical_failure": "He reports you for impersonating a graduate.",
            "checks": {
                "social": 1,
            },
            "money_gained": {"critical_success": "+S"},
            "effects": {
                "happiness": "+S",
                "social": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Book a consultation",
            "description": "He does have a degree.",
            "critical_success": "His advice is three honks and a long stare. It changes your whole outlook.",
            "success": "Oddly good advice. You leave with a plan.",
            "mild_success": "You pay, and get one useful honk.",
            "mild_failure": "You pay, and he eats your notes.",
            "failure": "He sends the bill before you've sat down, and then another.",
            "critical_failure": "He diagnoses you with being too slow and chases you into the road.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-M",
                "money": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Look at the sign and walk on",
            "key": "admire_the_brass_plate_and_walk_on",
            "description": "Somebody's using that degree.",
            "critical_success": "He sees you through the window and raises a wing. Old classmates. You're weirdly proud.",
            "success": "Good for him. You walk home smiling.",
            "mild_success": "You walk on, wondering why he's doing better than you.",
            "mild_failure": "He taps the glass until you look back.",
            "failure": "You walk into the brass plate.",
            "critical_failure": "He follows you home to ask you to give money to your old university.",
            "effects": {
                "happiness": "+S",
            },
        },
    ],
}
