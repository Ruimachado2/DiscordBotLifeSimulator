# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_runaway_wheelie_bin [freak_accidents/after_freak_runaway_wheelie_bin.py]: step_calmly_aside on a win (in 2 to 8 days)
#   after_freak_runaway_wheelie_bin_badly [freak_accidents/after_freak_runaway_wheelie_bin_badly.py]: step_calmly_aside on a loss (in 2 to 8 days)
# --- End of story links ---

# A wheelie bin breaks loose at the top of the hill on bin day.

EVENT = {
    "id": "freak_runaway_wheelie_bin",
    "title": "The Bin Has Broken Free",
    "description": (
        "It's bin day. Somewhere at the top of Cranberry Hill, a wheelie bin has slipped its "
        "kerb and is coming down the pavement at roughly the speed of a small car. It's full. "
        "It's rattling. It appears to be aiming.\n\n"
        "{name} is standing directly in its path, holding a pint of milk."
    ),
    "options": [
        {
            "label": "Stand firm and stop it",
            "description": "Brace yourself. You are stronger than refuse.",
            "critical_success": "You catch the bin one-handed and park it neatly. The whole street applauds. The council sends a certificate.",
            "success": "You stop the bin with a grunt and a skid. Your arms ache, but you are the hero of Cranberry Hill.",
            "mild_success": "You stop it, mostly by being flattened against a lamp post. Still, it stopped.",
            "mild_failure": "The bin bowls you over and carries on. You're bruised and smell faintly of last week's curry.",
            "failure": "The bin hits you like a wheeled wardrobe. You wake up in the gutter with a yoghurt pot on your head.",
            "critical_failure": "The bin does not slow down. Neither does the second one behind it.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "standing": {"critical_success": {"council": "+1"}},
            "deadly": "Run down by a wheelie bin on bin day",
        },
        {
            "label": "Dive into a hedge",
            "description": "The hedge is prickly. The bin is worse.",
            "critical_success": "You dive gracefully into the hedge and find a lost tenner in there. The bin thunders past harmlessly.",
            "success": "You roll into the hedge and the bin roars past. Leaves in your hair, life intact.",
            "mild_success": "You make the hedge, mostly. The bin clips your shoe off and keeps it.",
            "mild_failure": "The hedge is a holly bush. You are very, very prickly for a week.",
            "failure": "You miss the hedge and land on the pavement. The bin brushes past and spins you like a top.",
            "critical_failure": "The hedge spits you out. Straight back into the bin's path. It's a glancing blow, thankfully.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M"},
            "money_lost": {"mild_success": "-S"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Sprint downhill ahead of it",
            "description": "Outrun it. How fast can a bin really go?",
            "critical_success": "You run so fast you overtake a bus. The bin gives up at the roundabout. You've never felt so alive.",
            "success": "You reach the bottom first and duck down a side street. The bin careers off into the duck pond.",
            "mild_success": "You stay just ahead of it all the way down, wheezing. It veers off at the last second.",
            "mild_failure": "It catches you halfway down. You ride it for a bit before falling off.",
            "failure": "It catches you, scoops you up and deposits you in the duck pond with it.",
            "critical_failure": "It turns out a full bin on a steep hill can go very fast indeed.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Overtaken by a wheelie bin on Cranberry Hill",
        },
        {
            "label": "Step calmly aside",
            "description": "It's a bin. It can't steer.",
            "critical_success": "You step aside like a matador. The bin goes by, you bow, and a passing pensioner throws you a rose.",
            "success": "You step aside and it trundles past. Easy. You feel very grown up.",
            "mild_success": "You step aside. It wobbles toward you, then thinks better of it.",
            "mild_failure": "You step aside. So does the bin, somehow. You both end up in a heap.",
            "failure": "It can steer. It clips your hip on the way past and you sit down hard.",
            "critical_failure": "You step aside into the path of the recycling box, which was also escaping.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Send {hench} to deal with it",
            "description": "This is exactly what the wages are for.",
            "conditions": {"flags": ["has_henchperson"]},
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+M"},
            "failure_effects": {"money": "-S"},
            "critical_failure": "{hench} tackles the bin through a parked car's window. The car's owner sends you the bill.",
            "failure": "{hench} steers the bin neatly into a garden wall. The wall's owner would like paying.",
            "mild_failure": "{hench} misses, and the bin takes out a row of pots that you have to replace.",
            "mild_success": "{hench} stops it, mostly, and smells of yoghurt for the rest of the day.",
            "success": "{hench} steps out, raises one hand and the bin stops. 'All part of the job,' they say.",
            "critical_success": "{hench} stops the bin, wheels it home for the owner and collects a tip. You've never felt so well looked after.",
            "money_lost": {"critical_failure": "-S", "failure": "-S", "mild_failure": "-S"},
        },
    ],
}
