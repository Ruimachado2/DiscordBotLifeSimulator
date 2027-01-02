# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_secret_twin [relationships/secret_twin.py]: get_your_own_twin on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows rel_secret_twin, when "get_your_own_twin" went badly.

EVENT = {
    "id": "after_rel_secret_twin",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_secret_twin",
        "option": "get_your_own_twin",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "Seen Elsewhere",
    "description": "The **lookalike you recruited as your twin** hasn't given up the job. People keep thanking you for things you didn't do, all done under your name. This morning a woman at the bakery says you promised to open the new car park on Saturday.",
    "options": [
        {
            "label": "Go and open the car park",
            "description": "It's your name on the poster.",
            "critical_success": "Your speech is so good that the mayor cries and they give you a fee meant for a celebrity.",
            "success": "You cut the ribbon and get a voucher for your trouble.",
            "mild_success": "You cut the ribbon on the second go.",
            "mild_failure": "The lookalike turns up too and gets the bigger clap.",
            "failure": "You're asked to stand aside for the real one.",
            "critical_failure": "You cut the wrong ribbon and a marquee comes down on the brass band.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Have a word with them",
            "description": "There's only room for one of you.",
            "critical_success": "You agree a timetable: they take the boring bits for ever, happily.",
            "success": "They hand back your identity with a little bow.",
            "mild_success": "They agree to stop, on weekdays.",
            "mild_failure": "They say you're being very unlike yourself.",
            "failure": "They persuade you that you're the lookalike.",
            "critical_failure": "You both argue so well that your dentist refuses to see either of you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Take the thanks",
            "description": "Somebody may as well enjoy them.",
            "critical_success": "Free cakes, warm handshakes and a sash. It's a lovely life, being that good.",
            "success": "You collect a thank-you pie and ask no questions.",
            "mild_success": "You get a thank-you card for something involving a ladder.",
            "mild_failure": "Somebody also wants their ladder back.",
            "failure": "It turns out they borrowed money in your name, and here's the lender.",
            "critical_failure": "You're thanked for offering to clean up all the animal mess on the fete field, today.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"failure": "-S"},
        },
    ],
}
