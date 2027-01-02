# The Library Seat Coats

EVENT = {
    "id": "college_library_seat_coats",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Library Seat Coats",
    "description": (
        "It is exam week and the library is full. Every good desk has a coat on the chair and nobody sitting there. One coat has been there since Tuesday. It has started to look like it lives there.\n\nYou have an essay to finish and a flask of tea, and nowhere to put either."
    ),
    "options": [
        {
            "label": "Move the coat to the floor",
            "description": "Seats are for people. Coats are for coat hooks.",
            "critical_success": "You fold the coat neatly and sit down. A queue of grateful strangers forms behind you, and one of them gives you a flapjack.",
            "success": "You move the coat, sit down and write two thousand words. The coat's owner never turns up.",
            "mild_success": "You get the seat, but you write the whole essay feeling watched by a coat.",
            "mild_failure": "The owner returns with a coffee halfway through and gives you a long, sad look. You leave.",
            "failure": "The owner turns out to be on the other side of the shelf, and they have a very loud whisper.",
            "critical_failure": "The coat belongs to a lecturer. You lose marks because of it, and you never even knew.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "+XS"},
        },
        {
            "label": "Leave your own coat on a better chair",
            "description": "If you can't beat them, join them.",
            "critical_success": "Your coat sits on the best desk for three days. You study at home in your pyjamas and nobody ever finds out.",
            "success": "The coat holds the desk beautifully. You take a long lunch and come back to a perfect seat.",
            "mild_success": "The coat holds the seat for an hour, which is plenty for a sandwich.",
            "mild_failure": "Someone else's coat has moved yours, and now yours is on the floor.",
            "failure": "A librarian removes your coat and puts it in lost property with a label.",
            "critical_failure": "Your coat is declared abandoned and is auctioned at the library's summer fair for forty pence.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"critical_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_library_fine",
                            },
                        ],
                    },
                    "success": "No librarian will touch a coat with your name on it, after the moss book trouble. The desk is yours all term.",
                    "mild_success": "The librarians eye your coat, whisper your name and leave it, for now.",
                    "failure": "The librarians recognise your name in the collar. Your coat goes into lost property, filed under 'Moss'.",
                },
            ],
        },
        {
            "label": "Study on the stairs",
            "description": "Cold, bumpy, and nobody's coat is here.",
            "critical_success": "The stairwell is peaceful, you finish a draft, and a stranger with a flask pours you a tea out of kindness.",
            "success": "It's uncomfortable but quiet. You finish the essay with sore knees and a clear conscience.",
            "mild_success": "You get a few pages done. People step over you politely.",
            "mild_failure": "Everyone on the stairs wants to talk about their own essay. You write one paragraph.",
            "failure": "A trolley of returned books goes past, and so does your concentration.",
            "critical_failure": "You fall asleep sitting up and wake with the print of a stair on your cheek, and a deadline an hour closer.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"intelligence": "+S", "health": "-XS"},
            "critical_failure_effects": {"health": -15},
        },
        {
            "label": "Start a seat-sharing list",
            "key": "start_a_seat_sharing_rota",
            "description": "A sign-up sheet covered in plastic. You're good at this.",
            "critical_success": "The list is such a success that the university copies it. You are thanked in the library news.",
            "success": "Twelve people sign up. For one week, the library is the most polite place in the county.",
            "mild_success": "Four people sign up, and two of them are you.",
            "mild_failure": "The rota is ignored, but someone has drawn a small moustache on it.",
            "failure": "Two people fight over the Tuesday slot. The librarian is called.",
            "critical_failure": "The sheet is mistaken for a petition, and you receive forty angry emails about the vending machine.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
