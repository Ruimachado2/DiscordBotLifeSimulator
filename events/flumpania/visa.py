# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   activity_trips [activities/trips_abroad.py]: fly_back_to_flumpania (in 8 days)
#   flumpania_visa [flumpania/visa.py]: any option except fly_home, take_the_citizenship_test on a win (in 8 days)
#   travel_wrong_flight [travel_mishaps/wrong_flight.py]: any option (in 8 days)
# May book:
#   flumpania_parcel_home [flumpania/parcel_from_flumpania.py]: fly_home (in 4 to 12 days)
#   flumpania_visa [flumpania/visa.py]: any option except fly_home, take_the_citizenship_test on a win (in 8 days), if its conditions hold
# --- End of story links ---

# The visa from the wrong flight runs out: go home, become a citizen
# and stay for good, or overstay and hope nobody checks.

EVENT = {
    "id": "flumpania_visa",
    "title": "Your Visa Runs Out",
    "place": "flumpania",
    "followup_only": True,
    "conditions": {"flags": ["-flumpanian_citizen"]},
    "description": (
        "A border guard in a feathered helmet knocks on your door and taps "
        "the turnip stamp in your passport with his ceremonial spoon. "
        "It has wilted. That means your time is up.\n\n"
        "Behind him, a swan is holding a clipboard."
    ),
    "options": [
        {
            "label": "Fly home",
            "description": "It's been lovely. Mostly soup, but lovely.",
            "critical_success": "The whole street waves you off with ladles. The swan salutes. You land home rested, tanned and carrying a lifetime supply of turnips.",
            "success": "You pack your things, hug the goat goodbye and fly home with a suitcase full of turnips and stories nobody will believe.",
            "mild_success": "You fly home on a plane that only serves soup. You land a bit full of soup but glad to be back.",
            "mild_failure": "You fly home, but your luggage stays in Flumpania. It sends you a postcard. Customs at home confiscate your last turnip.",
            "failure": "The flight home is a cargo plane full of geese. You arrive home pecked, exhausted and smelling of goose.",
            "critical_failure": "The guard escorts you to the plane personally, singing the one-word anthem the whole way. You land home with it stuck in your head for weeks.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home"},
            "failure_sets": {"place": "home"},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Take the citizenship test",
            "description": "Three questions. All of them about soup.",
            "critical_success": "You answer all three questions before they're asked. The swan weeps. You're made a citizen, given a turnip passport and a small brass spoon of honour.",
            "success": "You pass. 'What is soup?' 'Soup.' Correct. You're a Flumpanian citizen now, with a passport that has a turnip on it. No visa will ever run out again.",
            "mild_success": "You scrape through on the eyebrow section. You're a citizen, though the swan writes 'hmm' on your form.",
            "mild_failure": "You fail the eyebrow section by a single raised eyebrow. You're put on the next plane home with a leaflet called 'Soup and You'.",
            "failure": "You call it a stew. The room goes silent. You are deported home within the hour, and banned from the word 'stew' for life.",
            "critical_failure": "You fail so badly that the swan bites you, the guard takes away your spoon and you are flown home in the luggage area with the goat.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"health": "-S"},
            "sets": {"flags": ["flumpanian_citizen"]},
            "failure_sets": {"place": "home"},
        },
        {
            "label": "Overstay quietly",
            "description": "Hide behind a turnip until they go away.",
            "critical_success": "The guard looks straight at you, shrugs and stamps a fresh turnip in your passport. 'Eight more days,' he whispers. 'I didn't see you.'",
            "success": "You hide in a turnip barrel until the guard leaves. Nobody comes back. You've got another eight days, probably.",
            "mild_success": "The guard finds you, but accepts a bowl of soup as a bribe. Eight more days, and he'll be back.",
            "mild_failure": "The swan spots you behind the turnip. You're marched to the airport and flown home, still holding it.",
            "failure": "The guard finds you in the barrel and deports you, barrel and all. You arrive home in a barrel. The neighbours have questions.",
            "critical_failure": "You're caught, fined for overstaying and for 'impersonating a vegetable', and flown home on the next plane.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "followup": {"event": "flumpania_visa", "in_days": 8},
            "failure_sets": {"place": "home"},
            "critical_failure_effects": {"money": -150},
        },
        {
            "label": "Argue it out in fluent Flumpanian",
            "description": "All three words, used like a clever lawyer.",
            "conditions": {"flags": ["speaks_flumpanian"]},
            "critical_success": "You argue so beautifully that the guard tears up the form, weeps and gives you his ceremonial spoon. You've got eight more days at the very least.",
            "success": "The guard is charmed to hear it spoken properly and stamps another week or so on your passport.",
            "mild_success": "He gives you a few more days, mostly to end the conversation.",
            "mild_failure": "He corrects your eyebrow and deports you to the end of the street, then the airport, then home.",
            "failure": "Wrong 'soup'. You have formally asked to be deported. He obliges.",
            "critical_failure": "You say something so rude about his feathers that you're flung onto the first plane home with no shoes.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"place": "home"},
            "followup": {"event": "flumpania_visa", "in_days": 8},
        },
        {
            "label": "Show him the Golden Turnip",
            "description": "Few have seen one. Fewer have argued with one.",
            "critical_success": "The guard kneels. You may stay as long as you like, or at least another week, and the swan gives you a small salute.",
            "success": "He gazes at it, removes his hat and stamps another week or so on your passport.",
            "mild_success": "He polishes it for you and allows a few more days.",
            "mild_failure": "He says he's seen a bigger one and walks you to the airport.",
            "failure": "He confiscates it 'for the nation', then gives it back with your deportation.",
            "critical_failure": "You drop it on his foot. You're home before it stops rolling.",
            "effects": {"happiness": "+M"},
            "conditions": {"flags": ["item_golden_turnip"]},
            "checks": {"social": 1},
            "failure_effects": {"stress": 20},
            "failure_sets": {"place": "home"},
            "followup": {"event": "flumpania_visa", "in_days": 8},
        },
    ],
}
