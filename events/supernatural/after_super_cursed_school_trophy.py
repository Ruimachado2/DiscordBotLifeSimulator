# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_cursed_school_trophy [supernatural/cursed_school_trophy.py]: tell_a_teacher on a loss (in 2 to 8 days)
# May book:
#   then_super_cursed_school_trophy [supernatural/then_super_cursed_school_trophy.py]: put_the_key_back_quietly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_cursed_school_trophy, when "tell_a_teacher" went badly.

EVENT = {
    "id": "after_super_cursed_school_trophy",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_cursed_school_trophy",
        "option": "tell_a_teacher",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Cup Business",
    "description": "**You told a teacher about the glowing netball cup**, and it did not go your way. Now there's a rumour that you started it all, and the cabinet key has turned up in your pencil case.",
    "options": [
        {
            "label": "Put the key back quietly",
            "description": "Nobody need ever know.",
            "critical_success": "You slip it back unseen, and the cup gives you a grateful little glint. The talk dies by lunch.",
            "success": "Back it goes. Not a soul notices, and you feel enormously clever.",
            "mild_success": "You get it back, but someone sees your sleeve and starts a fresh rumour.",
            "mild_failure": "The cabinet door won't shut and you have to lean on it through break.",
            "failure": "A prefect catches you with the key and writes it down with great care.",
            "critical_failure": "The cabinet tips, the trophies go everywhere, and the cup lands in your arms. Glowing.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "intelligence": "-XS"},
        },
        {
            "label": "Enjoy the rumour",
            "key": "own_the_rumour",
            "description": "If you're the curse person, be a good one.",
            "critical_success": "You give a lunchtime talk on the 1963 Cup that gets a standing ovation and a history merit.",
            "success": "People queue to hear it. You're now interesting, which is new.",
            "mild_success": "A few listen. One asks if you can curse her brother.",
            "mild_failure": "You lose your place in the story and end on the word 'netball'.",
            "failure": "Someone trips halfway through and everyone looks at you.",
            "critical_failure": "You're called in to explain why the younger years won't go past the cabinet.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Look it up in the library",
            "description": "There must be an explanation.",
            "critical_success": "You find the 1963 team photo and a note on how to thank the cup. It works, and your project gets top marks.",
            "success": "You find enough to know it only wants to be remembered. You feel much calmer.",
            "mild_success": "You learn a great deal about netball and not much about curses.",
            "mild_failure": "The only relevant page has been torn out very neatly.",
            "failure": "You fall asleep on the school magazines and miss a lesson.",
            "critical_failure": "The photo of the team turns to look at you. You leave the book open and run.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
