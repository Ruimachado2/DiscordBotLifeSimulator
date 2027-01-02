# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   twilight_reunion_slides [twilight/reunion_slides.py]: sail_around_the_islands, climb_the_big_hill on a win (in 4 to 10 days)
# --- End of story links ---

# The Last Voyage
# Old age: one last great adventure. Success ticks off a bucket-list
# dream.

EVENT = {
    "id": "twilight_last_voyage",
    "stages": ["senior"],
    "weight": 2,
    "title": "One Last Adventure",
    "description": (
        "At the over-seventies club, someone has pinned up a poster: "
        '"ADVENTURE FOR THE YOUNG AT HEART. NO EXPERIENCE NEEDED. '
        'SOME DANGER." Half the club has already signed up. The other half '
        "is pretending not to look.\n\n"
        "There are three trips on offer, and a tea urn."
    ),
    "options": [
        {
            "label": "Sail around the islands",
            "description": "Six old sailors and a leaky boat.",
            "critical_success": "Dolphins, sunsets and a storm you get through like a pirate. You come home with salt in your beard and a crew for life.",
            "success": "A week on the water. You learn every knot and three sea shanties.",
            "mild_success": "You're seasick for four days, but the fifth is glorious.",
            "mild_failure": "The boat never leaves the harbour. You spend a week in the harbour pub.",
            "failure": "The boat gets a leak and you scoop water out for two days.",
            "critical_failure": "A storm hits, the boat goes over, and the sea is very cold.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "money": "-M"},
            "failure_effects": {"health": -20},
            "sets": {"flags": ["bucket_voyage"]},
            "deadly": "Went down with the ship, at a grand old age",
        },
        {
            "label": "Climb the big hill",
            "description": "It has a café at the top.",
            "critical_success": "You reach the top first, overtaking a group of students. The view is stunning. So is the scone.",
            "success": "You make it, slowly. The view is worth every step.",
            "mild_success": "You make it to the café halfway up. You call it the top. Nobody argues.",
            "mild_failure": "You turn back at the first fence. Your knees have made a complaint.",
            "failure": "You twist your ankle and get carried down by a man with a donkey.",
            "critical_failure": "You fall into a bog and are rescued by a helicopter. It's on the news.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "sets": {"flags": ["bucket_summit"]},
        },
        {
            "label": "The coach tour to the seaside",
            "description": "Bingo on the bus. Fish and chips. Bliss.",
            "critical_success": "You win the coach bingo, get the best seat and have chips on the pier at sunset. Perfect day.",
            "success": "A lovely day out. You paddle in the sea and buy a stick of rock.",
            "mild_success": "It rains, but the chips are excellent.",
            "mild_failure": "The coach breaks down and you see the sea from a lay-by, in the distance.",
            "failure": "A seagull steals your chips, your hat and, somehow, a shoe.",
            "critical_failure": "The coach leaves without you. You get home on a milk float three days later.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S", "money": "-S"},
        },
        {
            "label": "Stay home and have the tea",
            "description": "Somebody has to look after the tea urn.",
            "critical_success": "You and the other stay-at-homes start a card club. It becomes the best thing in town.",
            "success": "A peaceful afternoon with the tea urn and a good book.",
            "mild_success": "It's quiet. You hear the others had a lovely time.",
            "mild_failure": "Everybody comes back with stories. You've got nothing to say.",
            "failure": "You spend a week looking at their holiday photos. All of them.",
            "critical_failure": "The tea urn floods the hall. You're blamed.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
