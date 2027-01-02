# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_cat_deepfake [internet_fame/cat_deepfake.py]: report_it_and_move_on on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_cat_deepfake, when "report_it_and_move_on" went well.

EVENT = {
    "id": "after_net_cat_deepfake_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_cat_deepfake",
        "option": "report_it_and_move_on",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Missing the Cat",
    "description": "You **reported the cat with your face**, and the original account came down. Now a small, sad queue of its followers has tracked you down, asking if you might knock something off a table, just once.",
    "options": [
        {
            "label": "Do it, just once",
            "description": "A single cup, live",
            "critical_success": "You nudge the cup, looking as rude as any cat, and they weep, clap and fill a tin with thank-you money.",
            "success": "The cup falls, the crowd sighs happily and they go home for good.",
            "mild_success": "It's a decent push, but you apologise to the cup, which spoils it.",
            "mild_failure": "You use the wrong hand, apparently, and they explain why at length.",
            "failure": "They want it again, and again, until you're out of crockery.",
            "critical_failure": "You knock over something you were very fond of, and they say the cat did it better.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Start a real cat video",
            "description": "Show them an honest cat",
            "critical_success": "A borrowed tabby steals every heart. The followers move over to it and you're free and a little bit famous.",
            "success": "A real cat does real cat things, and the crowd is soon won round.",
            "mild_success": "The cat sleeps throughout. Half of them love it anyway.",
            "mild_failure": "The cat leaves the frame and does not return.",
            "failure": "The cat looks at you, then at them, and takes their side.",
            "critical_failure": "The cat knocks your phone into the sink, live, to huge cheers.",
            "effects": {"happiness": "+S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send them away kindly",
            "description": "Your face is retired",
            "critical_success": "You speak so warmly about being yourself that they cry and print it on tea towels.",
            "success": "They understand and drift off, leaving a small card with a paw on it.",
            "mild_success": "They go, but one leaves a saucer of milk on your step.",
            "mild_failure": "They linger, miaowing quietly.",
            "failure": "They decide you're holding the cat hostage and make a placard.",
            "critical_failure": "They sit on your step overnight doing the judging face, which you know only too well.",
            "effects": {"stress": "-M", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
