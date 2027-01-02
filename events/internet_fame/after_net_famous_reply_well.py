# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_famous_reply [internet_fame/famous_reply.py]: delete_the_app_for_a_week on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_famous_reply, when "delete_the_app_for_a_week" went well.

EVENT = {
    "id": "after_net_famous_reply_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_famous_reply",
        "option": "delete_the_app_for_a_week",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Back Online",
    "description": "You **deleted the app for a week** and let the Dazzle Moonbeam business cool. Today you reinstall it and find she has just tagged you again: 'Go on then. What do you really think?'",
    "options": [
        {
            "label": "Finally explain",
            "description": "Kettles, in detail",
            "critical_success": "Your thoughtful essay on kettles charms her completely. She thanks you publicly and everyone wants your opinion.",
            "success": "She likes your answer and adds a little heart. That's the end of it, happily.",
            "mild_success": "She replies 'ok'. You read it forty times.",
            "mild_failure": "Your explanation has a typo in the only important word.",
            "failure": "Her fans pick it apart line by line.",
            "critical_failure": "You explain for so long that 'explain less' becomes a phrase with your face on it.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Say you love the song",
            "description": "A small, useful lie",
            "critical_success": "She believes you and sends a signed kettle, which you sell for a handsome sum.",
            "success": "She's pleased, the fans calm down and you're not in trouble any more.",
            "mild_success": "She says 'sure', which could mean anything.",
            "mild_failure": "A fan digs up your first comment and posts them side by side.",
            "failure": "She asks your favourite line. You do not know a line.",
            "critical_failure": "You quote the wrong singer's song. It is her biggest rival's.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "critical_failure_effects": {"social": -35, "happiness": -20},
        },
        {
            "label": "Delete it for good",
            "description": "A week was not enough",
            "critical_success": "Freed from it all, you take up a real hobby and are the happiest you've been in ages.",
            "success": "You remove it and feel light. Nobody can ask you to explain anything.",
            "mild_success": "You miss it at bus stops, but cope.",
            "mild_failure": "You keep tapping the empty space where it was.",
            "failure": "Everyone at the shop brings you updates anyway.",
            "critical_failure": "Your absence starts a theory that you're Dazzle herself, and people stare.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
    ],
}
