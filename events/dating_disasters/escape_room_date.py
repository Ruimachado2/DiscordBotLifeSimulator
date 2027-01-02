# Locked In with a Stranger

EVENT = {
    "id": "date_escape_room",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Locked In with a Stranger",
    "description": (
        "For a first date, you suggested an escape room. Your date, "
        "Persimmon, has taken it extremely seriously: tactical vest, head "
        "torch, and a laminated plan.\n\n"
        "Ten minutes in, the owner pops his head round the door and says "
        "he's lost the key. Also the room is slowly filling with "
        "inflatable ducks. That part is apparently 'normal'."
    ),
    "options": [
        {
            "label": "Solve the puzzles together",
            "description": "Two heads are better than one, even with ducks.",
            "critical_success": "You beat the record and burst out on a wave of ducks. Persimmon asks you out properly before you've even dried off.",
            "success": "You crack the final code with three seconds to spare and burst out in a flood of rubber ducks. Persimmon declares you their 'mission partner for life'.",
            "mild_success": "You escape in time, though you've called Persimmon 'Percy' all evening. They decide they like it and ask for a second date.",
            "mild_failure": "The owner lets you out, eventually. Persimmon shakes your hand firmly and calls it 'a useful exercise'.",
            "failure": "You solve every puzzle, but they all just open more puzzles. You come out six hours later, older and wiser, both of you named in the owner's will.",
            "critical_failure": "You enter the wrong code so many times the room locks down. The fire brigade frees you both at dawn. Persimmon files a report.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "friend_escape_room_lockout"}]},
                    "success": "You've been in a locked room with a plastic cat before, and you learned from it. Persimmon watches you go straight for the clue and looks very much in love.",
                    "mild_failure": "You spend ten minutes looking for a plastic cat that isn't in this one. Persimmon makes a note.",
                    "critical_failure": "It's the same company as the Pharaoh's Surprisingly Damp Tomb. The game master remembers you and locks the second door too.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+L", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Break down the door",
            "description": "Puzzles are for people with patience.",
            "critical_success": "The door flies off its hinges and lands in the car park. Persimmon films it, and you make the local news.",
            "success": "You charge the door with your shoulder and it flies open. Persimmon is so impressed they clap slowly for a full minute.",
            "mild_success": "The door gives way on the third charge. Persimmon is impressed, but your shoulder clicks for a week.",
            "mild_failure": "You bounce off the door, twice. Persimmon kindly pretends not to notice and picks the lock with a hairpin.",
            "failure": "You charge the wrong wall. It was cardboard. You fall into the next room, interrupting someone's very emotional wedding proposal.",
            "critical_failure": "You charge just as the owner opens the door. You sail across the lobby and into a display of souvenir ducks.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+M"},
        },
        {
            "label": "Hold a romantic duck picnic",
            "description": "Embrace the ducks. Make it a date.",
            "critical_success": "Your heart made of ducks and your terrible jokes are so charming that Persimmon asks for a second date on the spot. The owner frames a photo.",
            "success": "You arrange the ducks into a heart and share the snacks from Persimmon's vest. It's the most charming evening either of you has ever had.",
            "mild_success": "The picnic is lovely, though a duck squeaks loudly in the middle of your best line. Persimmon laughs and asks to see you again.",
            "mild_failure": "The picnic is nice for about two minutes before the ducks reach your knees. Persimmon is polite, but has to go.",
            "failure": "The ducks keep coming. Your picnic is buried. Persimmon has to dig you out using the laminated plan as a shovel.",
            "critical_failure": "The ducks fill the room to the ceiling. The owner rescues you both through the air vent, sneezing rubber dust.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Let Persimmon lead",
            "description": "They brought a head torch. Trust the head torch.",
            "critical_success": "Persimmon escapes in two minutes, breaks the venue record and thanks you in the victory speech. You did nothing. It was great.",
            "success": "Persimmon is a genius. They find a hidden lever in four minutes. You just stand there looking attractive and it works out brilliantly.",
            "mild_success": "Persimmon finds the exit, but makes you carry the laminated plan the whole time. And the vest. And some ducks.",
            "mild_failure": "Persimmon's plan works on paper, less so in practice. You get out when the owner remembers where the key was.",
            "failure": "Persimmon's plan involves you being lowered into a vent on a rope made of shoelaces. You get stuck. The ducks look on, judging.",
            "critical_failure": "Persimmon's plan involves stacking ducks into a staircase, with you as the bottom step. The owner finds you there in the morning.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
    ],
}
