# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   school_nibbles_memoir [school/nibbles_memoir.py]: negotiate_with_nibbles on a win (in 30 to 80 days)
# --- End of story links ---

# The Hamster Coup

EVENT = {
    "id": "school_hamster_coup",
    "stages": ["teen"],
    "title": "The Hamster Coup",
    "description": (
        "Nibbles, the class hamster, has seized control of Room 4B. He has "
        "barricaded the door with textbooks and is issuing demands on "
        "sticky notes: more sunflower seeds, a bigger wheel, and the "
        "resignation of the geography teacher.\n\n"
        "The class looks at you. You were his weekend carer once."
    ),
    "options": [
        {
            "label": "Negotiate with Nibbles",
            "description": "Bring seeds. Speak softly.",
            "critical_success": "Nibbles accepts your terms, hands back the classroom and appoints you his deputy. The geography teacher is moved to Room 5.",
            "success": "A bag of seeds and a promise of a new wheel. Nibbles stands down. You're a diplomat.",
            "mild_success": "He lets everyone out but keeps the whiteboard markers as hostages.",
            "mild_failure": "Nibbles takes the seeds and adds 'and a pony' to his demands.",
            "failure": "Nibbles bites you, then publishes a sticky note calling you a traitor.",
            "critical_failure": "Nibbles takes you hostage too. You spend a full double period in the stationery cupboard with him glaring at you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Storm the classroom",
            "description": "Through the window, like a film.",
            "critical_success": "You roll through the window, land perfectly and scoop Nibbles up in one move. The class chants your name.",
            "success": "You get in and recapture him. He's furious, but the lesson goes ahead.",
            "mild_success": "You get in, but Nibbles escapes into the walls. He'll be back.",
            "mild_failure": "You get stuck in the window. Nibbles writes a sticky note that just says 'LOL'.",
            "failure": "You fall through the window into the recycling bins. Nibbles watches, munching.",
            "critical_failure": "Nibbles had booby-trapped the windowsill with marbles. You go out of the second floor window far faster than you came in. Nibbles sends a very small wreath.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Slipped on a hamster's marbles",
        },
        {
            "label": "Support the revolution",
            "description": "Honestly, the geography teacher deserved it.",
            "critical_success": "The revolution succeeds. Nibbles becomes head of year and cancels all homework. You are his trusted advisor.",
            "success": "The geography teacher is replaced by a nice supply teacher. Nibbles gives you a medal (a sunflower seed).",
            "mild_success": "The revolution gets you one free period. Nibbles retires to his cage, satisfied.",
            "mild_failure": "The revolution collapses when Nibbles falls asleep. You're still on the list of people who helped him.",
            "failure": "The head teacher puts you in detention for 'aiding a rodent'.",
            "critical_failure": "Nibbles betrays you to the head teacher in exchange for a bigger wheel. Classic Nibbles.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Keep out of it",
            "description": "Go to the library. Read something.",
            "critical_success": "While everyone panics, you read three whole books. You come out the other side wiser and slightly smug.",
            "success": "A quiet morning in the library. You learn about volcanoes.",
            "mild_success": "Quiet, but you can hear the chanting from the library. Something about seeds.",
            "mild_failure": "The librarian thinks you're hiding from lessons and makes you put books on shelves.",
            "failure": "Nibbles notes your absence. A sticky note appears on your locker: 'COWARD'.",
            "critical_failure": "The coup spreads to the library. The library guinea pigs have joined Nibbles. You are surrounded.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"intelligence": "+S", "stress": "-XS"},
        },
        {
            "label": "Send for Gerald",
            "description": "It takes a hamster to talk to a hamster.",
            "critical_success": "Gerald has one quiet word. Nibbles resigns, apologises and asks to join him.",
            "success": "Gerald arrives by rucksack, negotiates over a seed and leaves Room 4B at peace.",
            "mild_success": "There is peace, but Gerald takes the bigger wheel as payment.",
            "mild_failure": "Gerald reads the demands and finds them reasonable.",
            "failure": "Gerald joins the barricade.",
            "critical_failure": "Gerald takes over personally. The sticky notes become much better organised.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "conditions": {"cast": {"hamster": "met"}},
        },
    ],
}
