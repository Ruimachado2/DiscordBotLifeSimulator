# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_geese_trouble [factions/geese_trouble.py]: go_about_in_a_false_moustache on a win (in 2 to 8 days)
# --- End of story links ---

# Follows faction_geese_trouble, when "go_about_in_a_false_moustache" went well.

EVENT = {
    "id": "after_faction_geese_trouble",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_geese_trouble",
        "option": "go_about_in_a_false_moustache",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Your Moustache Has Friends",
    "description": "Your **false moustache** fooled the geese nicely. It has fooled everyone else too. There's an invitation through your door for 'the distinguished stranger', to open a new flower bed by the pond.",
    "options": [
        {
            "label": "Open the flower bed",
            "description": "Cut the ribbon, keep the moustache on.",
            "critical_success": "You give a splendid speech. The geese applaud the stranger and you're paid for your trouble.",
            "success": "A tidy snip, polite honking and a free sandwich.",
            "mild_success": "You get through it with one side coming loose.",
            "mild_failure": "The glue itches so much you cut your own sleeve.",
            "failure": "The moustache droops into the soil mid-speech.",
            "critical_failure": "It blows off, in front of the entire pond, scissors in your hand.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Reveal yourself kindly",
            "description": "Peel it off and say sorry.",
            "critical_success": "Your honesty astonishes them. The notice is taken down then and there.",
            "success": "They think it over and let you by.",
            "mild_success": "They let you by, one at a time, slowly.",
            "mild_failure": "They want the apology again, louder.",
            "failure": "They think the apology is part of the disguise.",
            "critical_failure": "You pull off some of your own lip, and they are not moved.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"geese": "+3"},
                "success": {"geese": "+2"},
                "mild_success": {"geese": "+1"},
            },
        },
        {
            "label": "Let a friend wear it",
            "key": "lend_the_stranger_out",
            "description": "Someone else can have the honour.",
            "critical_success": "Your friend does it beautifully and buys you lunch out of the fee.",
            "success": "A friend wears it and all goes well.",
            "mild_success": "Your friend does it, but keeps the moustache.",
            "mild_failure": "Your friend sneezes it off.",
            "failure": "Your friend gives your name when asked.",
            "critical_failure": "Your friend joins the geese's side and tells them everything.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-XS", "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+XS"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
