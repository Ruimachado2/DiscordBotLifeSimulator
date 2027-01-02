# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hats_everyone [top_hats/everyone.py]: any option (next day)
# Always books:
#   hats_collection [top_hats/collection.py]: any option (next day)
# --- End of story links ---

# Day three: the hats start doing things.

EVENT = {
    "id": "hats_behaving",
    "title": "The Hats Are Humming",
    "once": True,
    "followup_only": True,
    "followup": {"event": "hats_collection", "in_days": 1},
    "description": "All over town the hats are humming, very gently, in the same key. Some are taller than yesterday. When two meet, they tip themselves, and their owners have to go along with it.",
    "options": [
        {
            "label": "Hum along",
            "description": "It's catchy.",
            "critical_success": "You find the harmony. Every hat in the street turns to listen, and you feel wonderful all day.",
            "success": "It's a good tune. You sleep very well.",
            "mild_success": "You hum until you've had enough, which is before the hats have.",
            "mild_failure": "You're a little bit out of tune. The hats stop and wait.",
            "failure": "You can't stop humming. It's still going at three in the morning.",
            "critical_failure": "You hum so loudly that the neighbours bang on the wall, hats and all.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Measure one",
            "description": "Mr Pemberton lends you the tape.",
            "critical_success": "Your figures are so good that the local paper buys them. The hats grow an inch an hour, on the hour.",
            "success": "You prove they're growing. Mr Pemberton shakes your hand for thoroughness.",
            "mild_success": "You get one reading before it wriggles.",
            "mild_failure": "You get a different answer every time.",
            "failure": "The hat tips itself and takes the tape measure in with it.",
            "critical_failure": "The tape goes in, and keeps going in. You let go just in time, and owe Mr Pemberton a tape.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Peep inside one",
            "description": "Just a little look.",
            "critical_success": "Inside is a small, perfect evening with fireflies. You put it back, feeling you've had a holiday.",
            "success": "There's lining, and a smell of somebody's best memory. You leave it be.",
            "mild_success": "It's dark in there. Bigger than the outside, perhaps.",
            "mild_failure": "Something inside says 'do you mind'.",
            "failure": "You drop something in. It was your house keys.",
            "critical_failure": "You lean in too far and have to be pulled out by the ankles.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Stay well away",
            "description": "Curtains shut.",
            "critical_success": "You have the best, quietest day you've had in years.",
            "success": "A nice day in. You can hardly hear it.",
            "mild_success": "You hear it through the walls, but it's only humming.",
            "mild_failure": "A hat taps on the window all afternoon.",
            "failure": "You miss everything and feel dreadfully left out.",
            "critical_failure": "Something tall comes down the chimney and hums at you.",
            "checks": {"social": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
