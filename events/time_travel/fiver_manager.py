# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_future_fiver [time_travel/future_fiver.py]: take_it_to_the_bank on a win (in 6 to 15 days)
# --- End of story links ---

# The bank that was expecting your fiver comes calling.

EVENT = {
    "id": "time_fiver_manager",
    "title": "The Manager Who Was Expecting You",
    "once": True,
    "after": {
        "event": "time_future_fiver",
        "option": "take_it_to_the_bank",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "description": "A manager from your bank, one with an odd smile, is on your doorstep holding your fiver in a clear bag. 'You paid this in,' she says. 'It isn't due to be printed for a very long while, and your great-great-grandchild would like to know where their pocket money went.'",
    "options": [
        {
            "label": "Pay it back",
            "description": "A fiver is a fiver.",
            "critical_success": "She's so pleased that she opens you an account that has already earned interest. A lot of it.",
            "success": "You hand over a fiver. She thanks you and leaves a thank-you card from someone not yet born, with a tenner in it.",
            "mild_success": "She takes it and gives you a receipt dated a long way off, with more change than you were owed.",
            "mild_failure": "She wants it with a hundred years of interest. It's less than you feared, but not by much.",
            "failure": "The interest is worked out in sandwiches. You're making them all afternoon and buying the bread.",
            "critical_failure": "She says it must be the same coins you were given. You spent those on crisps.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Ask about the great-great-grandchild",
            "description": "You have questions.",
            "critical_success": "She shows you a photo. They've got your ears and they look very happy. You keep the photo.",
            "success": "She can't say much, only that they're doing fine and like sandwiches. It's enough to make your week.",
            "mild_success": "'Nice enough,' she says. 'Careless with money. Runs in the family.'",
            "mild_failure": "She says she's not allowed to say, then pulls a face that keeps you up.",
            "failure": "She says you're asking the sort of thing that stops people being born, and shuts her folder.",
            "critical_failure": "She tells you everything, then remembers herself and waves a little light. You've lost the afternoon.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you have never seen it",
            "description": "Straight face.",
            "critical_success": "She studies you, laughs and tears up the form. 'They do that face as well,' she says.",
            "success": "She shrugs and says it'll come out in the wash, which in her line of work it literally will.",
            "mild_success": "She leaves, but takes down your door number twice.",
            "mild_failure": "She plays the bank's recording of you saying thank you.",
            "failure": "She freezes your account until you remember, which takes a day of being very sorry.",
            "critical_failure": "A second you arrives from next week and confirms you're fibbing.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
