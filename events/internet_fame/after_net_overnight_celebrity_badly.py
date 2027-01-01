# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_overnight_celebrity [internet_fame/overnight_celebrity.py]: delete_every_app on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_overnight_celebrity, when "delete_every_app" went badly.

EVENT = {
    "id": "after_net_overnight_celebrity_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_overnight_celebrity",
        "option": "delete_every_app",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Still Famous, Sadly",
    "description": "You **deleted every app**, and the fame carried on without you. A man with a lanyard is at the door offering to be your agent, speaking very softly in case you vanish again.",
    "options": [
        {
            "label": "Sign with him",
            "description": "Let a professional handle it",
            "critical_success": "He books one dignified advert, pays you handsomely and then politely makes everyone lose interest.",
            "success": "He handles the fuss and gets you a tidy fee for a single appearance.",
            "mild_success": "He gets you a voucher and opening duties at a car wash.",
            "mild_failure": "His ten per cent turns out to be of your biscuits.",
            "failure": "He charges a joining fee and then an un-joining fee.",
            "critical_failure": "He sells your eyebrow to a mascara firm without telling you, then sends you his fee.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": -150},
        },
        {
            "label": "Give one calm interview",
            "description": "Say you're fine, once",
            "critical_success": "Your calm is so dull that the world moves on by lunchtime. You're free.",
            "success": "They hear you out, pack up their tripods and leave.",
            "mild_success": "Most leave. One stays to do a feature on your doormat.",
            "mild_failure": "You're asked about the eyebrow for fifty minutes.",
            "failure": "You say 'no comment' so often it becomes a song.",
            "critical_failure": "You burst out crying about a sandwich and the clip goes round the planet.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Escape in disguise",
            "description": "A hat and a big coat",
            "critical_success": "You slip out, spend a glorious anonymous day at the seaside and come home to an empty pavement.",
            "success": "Nobody knows you. You buy chips in peace for the first time in ages.",
            "mild_success": "You get as far as the corner before someone squints.",
            "mild_failure": "The hat is so large that it draws its own crowd.",
            "failure": "A false moustache falls into your tea in front of a camera.",
            "critical_failure": "You're recognised by one eyebrow and chased into a hedge.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
        },
    ],
}
