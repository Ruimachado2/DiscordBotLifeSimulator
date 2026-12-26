# The New Seating Plan

EVENT = {
    "id": "school_seating_plan",
    "stages": ["teen"],
    "title": "The New Seating Plan",
    "description": (
        "A new seating plan has appeared on the board, drawn up by a teacher with a ruler and no mercy. You have been moved to the front, next to a boy who hums and a girl who has colour-coded her own elbows.\n\n"
        "Your friends are all at the back. They are waving at you like a ship on the horizon."
    ),
    "options": [
        {
            "label": "Make friends with the humming boy",
            "description": "He is clearly a mystery.",
            "critical_success": "The humming turns out to be a whole symphony. You are now in a band, and you have your own tambourine.",
            "success": "He hums the theme tune to every lesson. You start joining in. The teacher doesn't mind.",
            "mild_success": "You get used to the humming. It is quite soothing, like a fridge.",
            "mild_failure": "You ask about the humming. He explains it, at length. It is a list of trains.",
            "failure": "The humming gets in your head and you start doing it too. The teacher thinks it is you.",
            "critical_failure": "You hum back. The whole row is now humming and the teacher gives you all a detention.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "school_detention_choir"}]},
                    "success": "It's him, the first note from the detention choir. He gives you a solemn nod and you take the harmony.",
                    "mild_success": "He hums the detention song all through maths. It's nice to be remembered.",
                    "failure": "He wants to get the whole detention choir back together, now, in double science. You are blamed.",
                }
            ],
        },
        {
            "label": "Pass notes to the back row",
            "description": "A postal service, in secret.",
            "critical_success": "Your notes become so famous that other classes start a service. You are the school's most elegant courier.",
            "success": "The notes arrive fast, folded into stars. Nobody gets caught, and the teacher is the last to know.",
            "mild_success": "Half the notes arrive. The other half end up on the floor under a boy called Dylan.",
            "mild_failure": "A note goes to the wrong person. A girl you do not know writes back with great enthusiasm.",
            "failure": "The teacher intercepts a note and reads it aloud. It was about the teacher.",
            "critical_failure": "The note is read aloud, then pinned to the board for the term. It has your name on it, in bubble writing.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "stress": "+S"},
        },
        {
            "label": "Use the front row to your advantage",
            "description": "You may as well learn something.",
            "critical_success": "You get every answer right and the teacher starts calling you 'my star'. You are in a cloud of chalk and praise.",
            "success": "It turns out you can actually hear the teacher from here. A strange new world, full of facts.",
            "mild_success": "You learn a bit more than usual. It is rather uncomfortable, like wearing a new coat.",
            "mild_failure": "You are so near you can see the teacher's notes. They say 'do not panic'.",
            "failure": "You are asked every question for the whole term. You are suddenly the class expert and not in a nice way.",
            "critical_failure": "The teacher's chalk dust triggers a sneezing fit. You are moved again, this time to the corridor.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "+S"},
        },
        {
            "label": "Quietly swap seats",
            "description": "Nobody will notice.",
            "critical_success": "You swap so smoothly the teacher thinks the plan always was like that. You are rewarded with a lovely spot by the window.",
            "success": "You slide into the back corner with a friend and nobody says a word. A triumph of stealth.",
            "mild_success": "You swap for half the lesson before the teacher says 'back'. A decent run.",
            "mild_failure": "You get caught halfway across the room. You pretend to be looking for a pencil.",
            "failure": "The teacher spots you and moves you to a desk right beside the teacher's. It has a lamp.",
            "critical_failure": "You swap into a seat that was a trap. It has a sign, and the sign says 'Troublemakers'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "+M"},
        },
    ],
}
