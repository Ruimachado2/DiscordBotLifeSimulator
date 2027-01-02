# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_car_park_ticket [dating_disasters/after_date_car_park_ticket.py]: speak_calmly_to_the_intercom on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Car Park Ticket

EVENT = {
    "id": "date_car_park_ticket",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Lost Ticket",
    "description": (
        "The film was lovely. The walk back to the multi-storey was lovelier. "
        "Then your date's car reaches the exit barrier, you pat your pockets and "
        "realise that the ticket, which you were looking after, is gone.\n\n"
        "The barrier is down. The intercom is crackling. Behind you, a "
        "queue of headlights is forming, and your date is trying very hard to "
        "look as if this is perfectly normal."
    ),
    "options": [
        {
            "label": "Speak calmly to the intercom",
            "description": "A real human is behind it. Probably.",
            "critical_success": "The voice is kind, lifts the barrier and wishes you both a lovely evening. Your date says you handled it beautifully.",
            "success": "You explain the situation and a bored voice lets you through, with a sigh.",
            "mild_success": "It takes six minutes and your full name, but the barrier lifts.",
            "mild_failure": "The voice asks for your date of birth, your mother's maiden name and the colour of the car.",
            "failure": "The intercom says 'lost ticket fee, thirty pounds', and your date offers to pay some of it with a pained smile.",
            "critical_failure": "The intercom starts to play a song, and the barrier does not lift for the whole of it.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Search the whole car",
            "description": "It must be under a seat. Surely.",
            "critical_success": "You find the ticket, ten pounds and your date's long-lost earring. Your date claps and says you've earned the ten pounds.",
            "success": "The ticket was in the sun visor, where you put it so it wouldn't get lost.",
            "mild_success": "You find it after three minutes, stuck to a crisp packet.",
            "mild_failure": "You find eleven old tickets, and none of them are the one.",
            "failure": "You find a very old sandwich. Your date says it isn't theirs, a bit too quickly.",
            "critical_failure": "You find the ticket, but it is the wrong one, from 2019, and it's a parking fine. You gallantly offer to pay half.",
            "checks": {"intelligence": 1, "fitness": 1},
            "money_lost": {"critical_failure": -70},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Reverse out and take the other exit",
            "description": "It's a car park, not a prison.",
            "critical_success": "The other exit is open, free and surprisingly pretty, with a view of the sunset.",
            "success": "You spot the way round the ramp and point, and your date calls you a genius.",
            "mild_success": "It takes three goes up a ramp, but you get there.",
            "mild_failure": "You direct your date the wrong way round the one-way system and a van flashes you.",
            "failure": "Every exit has the same barrier, and the same intercom, and the same sad crackle.",
            "critical_failure": "You both end up on level four, going round a pillar, with you saying 'it's fine' over and over.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "critical_success": "You swap seats and reverse up a full spiral ramp in one move. Your date asks who taught you, and looks at you in a new way.",
                    "success": "You swap seats and reverse round the ramp without touching a thing, which is a licence well earned. Your date calls you a genius.",
                    "failure": "You swap seats and take the wheel. All that driving practice, and every exit still has the same barrier and the same sad crackle.",
                }
            ],
        },
        {
            "label": "Pay the fee gallantly",
            "description": "Money is only money. Romance is forever.",
            "critical_success": "Your date insists on splitting it, and says it's the most romantic thing a car park has ever offered.",
            "success": "You pay with style, and your date is charmed by your lack of fuss.",
            "mild_success": "You pay and sigh, and they pat your arm.",
            "mild_failure": "The machine eats your first note, and you feel less gallant.",
            "failure": "The machine only takes coins, and you pay in a handful of pennies.",
            "critical_failure": "You overpay by accident and the machine is, as always, not sorry.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+S", "social": "+M", "money": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
