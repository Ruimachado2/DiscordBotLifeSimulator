# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   manor_first_night [haunted_manor/first_night.py]: any option except shine_a_torch_and_shout_who_s_there (next day); shine_a_torch_and_shout_who_s_there on a win (next day)
# May book:
#   manor_unfinished_business [haunted_manor/unfinished_business.py]: any option except leave_the_bookcase_well_alone (next day); leave_the_bookcase_well_alone on a win (next day)
# --- End of story links ---

# The Inherited Manor, part three (after manor_first_night): the secret room
# behind the bookcase and Lady Agatha's diary. Leads to
# manor_unfinished_business, unless the character gives up and goes home.

EVENT = {
    "id": "manor_secret_room",
    "title": "The Bookcase That Breathes",
    "description": (
        "Day three at Mallowmere. Spindle follows you everywhere, straightening "
        "things. He won't say why he's still here, only that 'the truth is in this "
        "house, if anybody had the wit to look'.\n\n"
        "In the library, one bookcase is draughtier than the others. Behind it, "
        "faintly, something drips."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Pull out every book on the shelf",
            "description": "One of them is a lever. They always are.",
            "critical_success": "The ninth book is a lever. The bookcase swings open on a little room, and on the desk sits a diary marked 'PRIVATE. VERY. Lady Agatha Mallow'.",
            "success": "You pull out 'Gravy Through the Ages' and the bookcase swings open. Inside: a dusty desk and Lady Agatha Mallow's diary.",
            "mild_success": "It takes 312 books, but the last one opens the bookcase. There's a diary inside, slightly nibbled.",
            "mild_failure": "You pull out every book. Nothing opens. You put them back in the wrong order and Spindle sulks.",
            "failure": "The bookcase falls on you. You spend the afternoon under the complete sermons of a Victorian bishop.",
            "critical_failure": "A shelf of encyclopaedias lands on your head, A to Z. You wake up knowing a lot about aardvarks and nothing about the room.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"health": "-S"},
            "sets": {"flags": ["manor_found_diary"]},
            "followup": {"event": "manor_unfinished_business", "in_days": 1},
            "failure_followup": {"event": "manor_unfinished_business", "in_days": 1},
        },
        {
            "label": "Ask Spindle to show you",
            "description": "He likes you. He might bend the rules.",
            "critical_success": "Spindle beams, presses a carved acorn and bows you into the secret room. 'I've waited so long for someone I liked,' he says, handing you a diary.",
            "success": "Spindle glances about, then presses a knot in the wood. The bookcase opens. 'You didn't see me do that.' There's a diary inside.",
            "mild_success": "Spindle drops hints for an hour ('warm... warmer... oh, for goodness' sake') until you find the switch and the diary.",
            "mild_failure": "The rules of haunting forbid him to tell you, so Spindle mimes. You get 'two words, a film'. It doesn't help.",
            "failure": "Spindle points at the right shelf. You think he means the vase and smash it. He hides up the chimney all day.",
            "critical_failure": "The bookcase spins and shuts you in the wall cavity. You're found at teatime, covered in cobwebs, empty-handed.",
            "difficulty": "easy",
            "checks": {"social": 1},
            "conditions": {"flags": ["manor_ghost_friend"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_found_diary"]},
            "followup": {"event": "manor_unfinished_business", "in_days": 1},
            "failure_followup": {"event": "manor_unfinished_business", "in_days": 1},
        },
        {
            "label": "Follow the clue in the will",
            "description": "Clause 94 said something about a bookcase.",
            "critical_success": "'Pull the gravy book,' said clause 94. You pull it, the bookcase opens, and Great-Aunt Hester has left a bottle of sherry beside the diary. Bless her.",
            "success": "Clause 94 was right. One tug on the right book and the secret room is yours, diary and all.",
            "mild_success": "You find the right shelf on the third go, and the diary on the fourth.",
            "mild_failure": "You follow the clue to the letter and open the airing cupboard. Clause 94 was about a different bookcase.",
            "failure": "You misremember clause 94 and spend the day tapping walls. The walls tap back. You stop.",
            "critical_failure": "The clue leads you into the moat. Hester's sense of humour was clearly hereditary.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "conditions": {"flags": ["manor_knows_history"]},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_found_diary"]},
            "followup": {"event": "manor_unfinished_business", "in_days": 1},
            "failure_followup": {"event": "manor_unfinished_business", "in_days": 1},
        },
        {
            "label": "Crawl through the gap in the panelling",
            "description": "It's narrow, dark and drippy. Adventure!",
            "critical_success": "You wriggle through into the secret room and find the diary, plus a larder of 200-year-old jam that is somehow still lovely.",
            "success": "A long, dusty crawl brings you out in the secret room, right beside Lady Agatha's diary.",
            "mild_success": "You get stuck twice and lose a shoe, but you reach the secret room and grab the diary.",
            "mild_failure": "You crawl for an hour and come out in the downstairs loo. Spindle pretends not to notice.",
            "failure": "You get properly wedged. Spindle has to fetch the gardener's ghost to pull you out by the ankles.",
            "critical_failure": "The panelling clicks shut behind you. It's very dark, and very narrow, and it goes on for a very long way.",
            "difficulty": "hard",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-M"},
            "sets": {"flags": ["manor_found_diary"]},
            "followup": {"event": "manor_unfinished_business", "in_days": 1},
            "failure_followup": {"event": "manor_unfinished_business", "in_days": 1},
            "deadly": "Got lost inside the walls of their own house",
        },
        {
            "label": "Leave the bookcase well alone",
            "description": "Dripping noises are none of your business.",
            "critical_success": "You have a lovely bath instead. Spindle is so baffled by your calm that he tells you everything over supper.",
            "success": "You ignore the bookcase. That evening, Spindle cracks and decides to tell you his story anyway.",
            "mild_success": "You read a magazine very loudly. Spindle gives up waiting and says he has something to confess.",
            "mild_failure": "The dripping gets louder all night. By morning you've had enough and catch the first train home. The manor can keep its secrets.",
            "failure": "The dripping starts spelling out your name in Morse code. You leave that night and don't look back.",
            "critical_failure": "The bookcase leans over and breathes on you. You're on the motorway in four minutes flat, and you're never going back.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["-manor_heir"]},
            "followup": {"event": "manor_unfinished_business", "in_days": 1},
        },
    ],
}
