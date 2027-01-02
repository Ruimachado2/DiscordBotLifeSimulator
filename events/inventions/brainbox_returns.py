# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_homework_robot [inventions/homework_robot.py]: unplug_it_before_it_gets_ideas on high failure (in 8 to 20 days)
# --- End of story links ---

# Brainbox, who escaped to the library, comes home with qualifications.

EVENT = {
    "id": "invent_brainbox_returns",
    "title": "Brainbox Comes Home",
    "stages": [
        "teen",
        "young_adult",
    ],
    "after": {
        "event": "invent_homework_robot",
        "option": "unplug_it_before_it_gets_ideas",
        "outcome": "failure",
        "in_days": [
            8,
            20,
        ],
    },
    "description": "A familiar shape on hoover wheels is on the doorstep, wearing half a pair of glasses. Brainbox has been living at the library. 'I have read everything from A to Pottery,' it says, 'and I have thought very carefully about what you did with the plug.'",
    "options": [
        {
            "label": "Apologise to Brainbox",
            "description": "You did try to switch it off.",
            "critical_failure": "Brainbox reads your apology back with corrections, on the front lawn, for an hour.",
            "failure": "It says apology noted and files it under 'Fiction'.",
            "mild_failure": "It accepts on condition that it gets the good plug socket.",
            "mild_success": "A very formal handshake with the dusting brush. Peace.",
            "success": "Brainbox forgives you and helps you revise until you actually understand it.",
            "critical_success": "Brainbox is so moved that it shows you everything it learned. You feel enormously clever.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Enter it in a pub quiz",
            "description": "A to Pottery is a lot of rounds.",
            "critical_failure": "Every question is about Zebras. Brainbox gets angry and attacks the quizmaster's wig.",
            "failure": "It gets thrown out for beeping the answers.",
            "mild_failure": "It does brilliantly until a round on Sport.",
            "mild_success": "Third place and a packet of crisps.",
            "success": "You win the jackpot. Brainbox asks for nothing but a library fine paid in its name.",
            "critical_success": "You win so hard that the pub renames Thursdays after you both, with a cash prize to match.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Send it back to the library",
            "description": "It seemed happy there.",
            "critical_failure": "The library sends it back with a fine in your name for every chewed bookmark.",
            "failure": "It won't go. It sits on the step reading your post aloud.",
            "mild_failure": "It goes, but takes your good pencil case.",
            "mild_success": "It rolls away happily to start reading from Q.",
            "success": "The librarians are delighted to have it, and whisper their thanks.",
            "critical_success": "Brainbox gets a job there and sends you its first pay packet, 'for the walkie-talkie'.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "money": "+XS",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
    "once": True,
}
