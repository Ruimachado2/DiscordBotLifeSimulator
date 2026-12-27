# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_frog_petition [weather/frog_petition.py]: speak_for_them on a big win (in 5 to 14 days)
# --- End of story links ---

# The Grand Opening of the Ditch

EVENT = {
    "id": "wx_ditch_opening",
    "after": {
        "event": "wx_frog_petition",
        "option": "speak_for_them",
        "outcome": "big_win",
        "in_days": [5, 14],
    },
    "once": True,
    "title": "The Grand Opening of the Ditch",
    "description": "The ditch and a half you won for the frogs is finished. There is a ribbon, a damp "
    "crowd and a very small pair of scissors, and they are waiting for you.",
    "options": [
        {
            "label": "Make a speech",
            "description": "Short, and moist.",
            "critical_success": "The frogs rise as one. You are named Patron of the Half, which "
            "is the best bit of the ditch.",
            "success": "A fine speech. Even the man from the council claps.",
            "mild_success": "They like the middle of it.",
            "mild_failure": "You say 'toads and gentlemen'.",
            "failure": "Your speech is drowned out by a great deal of croaking, on purpose.",
            "critical_failure": "You step back for the applause and into the ditch, and the "
            "whole half empties.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {"success": {"council": "+1"}},
            "sets": {"rep": {"frogs": "+1"}},
        },
        {
            "label": "Be first to paddle",
            "description": "Somebody has to test it.",
            "critical_success": "The water is perfect. You float there all afternoon feeling "
            "about nineteen.",
            "success": "Cool, clear and only slightly frogged.",
            "mild_success": "Pleasant, up to the ankle.",
            "mild_failure": "Something in there has opinions about your toes.",
            "failure": "You come out green to the knee.",
            "critical_failure": "You pull out the plug. Nobody knew there was a plug.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Cut the ribbon and slip away",
            "description": "Snip, wave, gone.",
            "critical_success": "One perfect snip. The frogs are so impressed by your brevity "
            "that they send a lily.",
            "success": "Snip. Done. Home for tea.",
            "mild_success": "It takes three goes with the little scissors.",
            "mild_failure": "You're caught at the gate and made to admire the drain.",
            "failure": "You cut the chairman's sash instead.",
            "critical_failure": "The ribbon was holding up the marquee.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
