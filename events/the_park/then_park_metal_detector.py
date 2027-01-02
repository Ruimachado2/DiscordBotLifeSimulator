# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_park_metal_detector [the_park/after_park_metal_detector.py]: dig_alongside_him on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_park_metal_detector, when "dig_alongside_him" went badly.

EVENT = {
    "id": "then_park_metal_detector",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_park_metal_detector",
        "option": "dig_alongside_him",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Trowel School",
    "description": "**Your digging with the park keeper did not go well.** He blames himself, not you, and has drawn up a twelve-week course in the use of the spade, beginning with Holding It.",
    "options": [
        {
            "label": "Enrol",
            "description": "Week one: the handle",
            "critical_success": "You're a natural once shown. He hands you a certificate and the finder's share of an old tin of coins.",
            "success": "You learn to dig a lovely clean hole.",
            "mild_success": "You pass Holding It, narrowly.",
            "mild_failure": "You're kept back a week.",
            "failure": "You hold it by the wrong end with total confidence.",
            "critical_failure": "The demonstration hole floods and takes his deckchair with it.",
            "effects": {"intelligence": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Offer to make the tea",
            "description": "Do what you're good at",
            "critical_success": "Your tea is so good that he calls you the finest assistant in forty years and fills your arms with tomatoes.",
            "success": "Everyone's happier with you near a kettle.",
            "mild_success": "He likes the tea, though it's not on the course.",
            "mild_failure": "You put the sugar in his seed tin.",
            "failure": "You water the wrong thing with the pot.",
            "critical_failure": "The flask goes down the hole and he climbs in after it.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Make your excuses",
            "description": "Back away from the shed",
            "critical_success": "You leave so graciously that he's touched, and sends you off with a bunch of sweet peas.",
            "success": "He nods sadly and crosses your name off.",
            "mild_success": "He says the offer stands.",
            "mild_failure": "He sends the course notes, all of them.",
            "failure": "He thinks you didn't like his spade.",
            "critical_failure": "You back into the potting bench and a season's seedlings go over.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
