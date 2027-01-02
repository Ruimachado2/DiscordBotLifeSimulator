# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   time_dinosaur_egg [time_travel/dinosaur_egg.py]: keep_it_as_a_pet on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The Dinosaur in the Shed

EVENT = {
    "id": "time_shed_dinosaur",
    "stages": ["adult", "senior"],
    "weight": 0.6,
    "title": "The Dinosaur in the Shed",
    "description": "There's a crack in time at the back of your garden shed. You know because a dinosaur came through it this morning. It's only the size of a chicken, but it's very confident.\n\nIt's eaten your seed potatoes and is now staring at next door's cat in a way you don't like.",
    "options": [
        {
            "label": "Put it back through the crack",
            "description": "Pick it up and pop it home.",
            "critical_success": "It goes back happily, then returns with a fossilised thank-you card. The museum gives you a fortune for it.",
            "success": "You pop it back through the crack and seal it with duct tape. The shed is quiet again.",
            "mild_success": "It goes back, but it brings a friend through on the way out. A slightly bigger friend.",
            "mild_failure": "It goes back, but takes your trowel and most of your thumb with it.",
            "failure": "It pecks you all the way to the crack and you're covered in tiny, painful bites.",
            "critical_failure": "It pecks you so many times it's quite a scandal in the local paper. The headline is not kind.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Pecked to death by a very small dinosaur from the shed",
            "money_lost": {"mild_failure": "-XS"},
            "money_gained": {"critical_success": "+XL"},
        },
        {
            "label": "Keep it as a pet",
            "description": "It's sort of cute, in a prehistoric way.",
            "critical_success": "It's the perfect pet: it eats slugs, guards the house and wins Best in Show at the village fete.",
            "success": "It settles in nicely and sleeps on the compost heap. It eats every snail in the garden.",
            "mild_success": "It's a good pet, but it eats the postman's trousers. Just the trousers.",
            "mild_failure": "It lays an egg in your shoe. The egg is hatching.",
            "failure": "It and next door's cat go to war. The cat wins, but your living room loses.",
            "critical_failure": "It invites the rest of its herd through. Your garden is now the Cretaceous.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "sets": {"pets": "+1"},
        },
        {
            "label": "Call the museum",
            "description": "This is the find of the century.",
            "critical_success": "The museum is ecstatic. They name the dinosaur after you, and your face is on a stamp.",
            "success": "The museum sends someone round and gives you a reward and a free annual pass.",
            "mild_success": "The museum is interested but wants proof. The dinosaur refuses to come out for photos.",
            "mild_failure": "The museum sends a man who falls through the crack and comes back a week later with a spear.",
            "failure": "The museum says you've broken about nine laws of physics and sends you a fine.",
            "critical_failure": "The museum takes the dinosaur, the shed and you, for the 'Odd Britain' exhibition.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["mus_volunteer"]},
                    "success": "The museum is just you and a list of shifts. They give you a reward for finding it and a free annual pass you already had.",
                    "failure": "The museum says volunteers of all people should know the laws of physics, and sends a fine.",
                }
            ],
        },
        {
            "label": "Shut the shed and walk away",
            "description": "Not your problem. Not your century.",
            "critical_success": "You shut the shed and when you open it a week later there's just a neat pile of potatoes and a tiny claw print saying 'sorry'.",
            "success": "You shut the door. The scratching stops after a day. You don't ask questions.",
            "mild_success": "You shut the door, but the dinosaur has a key. Nobody knows how.",
            "mild_failure": "The dinosaur reorganises the shed while you're not looking. You can't find anything.",
            "failure": "The dinosaur eats through the shed wall and your dinner, in that order.",
            "critical_failure": "You come back to find the shed is now 65 million years old and covered in ferns.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"failure": "-S"},
            "effects": {"stress": "-M"},
        },
    ],
}
