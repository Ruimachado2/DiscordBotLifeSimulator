# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_ringtone_remix [internet_fame/ringtone_remix.py]: make_your_own_remix on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_ringtone_remix, when "make_your_own_remix" went badly.

EVENT = {
    "id": "after_net_ringtone_remix_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_ringtone_remix",
        "option": "make_your_own_remix",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Sound of the Summer",
    "description": "Your own **remix of the ringtone** did not go to plan. This has not put DJ Brian off. He now wants you on stage at a village fete to 'perform the original ring' live.",
    "options": [
        {
            "label": "Ring on cue",
            "description": "One phone, one moment",
            "critical_success": "Your phone rings at the perfect beat. The fete erupts and DJ Brian hands you a fat envelope.",
            "success": "It rings, the crowd dances and you're paid in cash and candyfloss.",
            "mild_success": "It rings a bar late. People dance out of kindness.",
            "mild_failure": "You've left it on silent and have to hum.",
            "failure": "It's a call from the dentist, on the big speakers.",
            "critical_failure": "Your phone flies from your hand into the hook-a-duck pool.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Bring the kazoo back",
            "description": "A second chance for the kazoo",
            "critical_success": "You've been practising. The solo is so stirring that DJ Brian kneels.",
            "success": "A clean, confident kazoo. Nobody laughs who isn't meant to.",
            "mild_success": "Two good notes and a wet one.",
            "mild_failure": "The kazoo is drowned out by the tombola.",
            "failure": "It gets stuck on a squeak and you can't make it stop.",
            "critical_failure": "You inhale at the worst moment and are led to the first aid tent.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
        {
            "label": "Turn him down politely",
            "description": "The ring has retired",
            "critical_success": "DJ Brian is deeply moved that you care so much about your art, and sends you some money anyway.",
            "success": "He takes it well. The summer finds another sound.",
            "mild_success": "He accepts, but records your 'no' and puts it in a song.",
            "mild_failure": "He asks again every morning for a while.",
            "failure": "He performs it himself, with your name on the poster.",
            "critical_failure": "Your refusal becomes the new remix, and it's enormous.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
