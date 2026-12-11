# The Body Double

EVENT = {
    "id": "celeb_body_double",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Body Double",
    "description": (
        "A casting agent stops you in the street, squints, and gasps. "
        "You look 'almost exactly' like action-film legend Rex Granitejaw, "
        "if he'd been left out in the rain.\n\n"
        "Rex refuses to do his own stunts, his own interviews or his own "
        "birthday parties. They need you today. The pay is ridiculous."
    ),
    "options": [
        {
            "label": "Do the helicopter stunt",
            "description": "Jump from a helicopter onto a moving lorry.",
            "success": "You land perfectly on the lorry, roll, and stand up dramatically in slow motion. The director cries. Rex takes all the credit, but you get a huge bonus.",
            "failure": "You land in a lorry full of custard. The shot is so good they keep it in the film. Rex is now known for 'the custard scene'. You spend a month in hospital.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"health": "-XXL", "happiness": "-S"},
            "deadly": "Missed the lorry full of custard during a helicopter stunt"
        },
        {
            "label": "Do his chat show interview",
            "description": "Talk about 'your' new film. You haven't seen it.",
            "success": "You invent a plot involving a time-travelling submarine. The audience loves it so much the studio rewrites the actual film to match.",
            "failure": "You confidently describe the film as 'a gentle romance about bees'. It's a war film. Rex's career takes a strange turn into bee movies.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "+M"}
        },
        {
            "label": "Attend his family birthday",
            "description": "It's his gran's 90th. She has bad eyesight.",
            "success": "Gran adores you and says you're 'much nicer than usual'. You leave with three slices of cake and an invitation to Christmas.",
            "failure": "Gran's eyesight is perfect. She knows instantly. She doesn't tell anyone, but she makes you do the washing up and win the pub quiz for her.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "-XS"}
        },
        {
            "label": "Turn it down",
            "description": "You have dignity. And a dentist appointment.",
            "success": "You walk away proudly. A week later Rex's film flops and you feel smug for a month.",
            "failure": "They hire a mannequin instead. The mannequin gets an award. You watch it from your sofa.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"}
        }
    ]
}
