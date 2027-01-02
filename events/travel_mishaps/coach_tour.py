# The Coach Tour

EVENT = {
    "id": "travel_coach_tour",
    "title": "The Mystery Coach Tour",
    "description": (
        "You've booked a 'Mystery Coach Tour of Historic Gardens' with the local over-sixties club. So far you've visited a garden centre, a different garden centre and a car park. The tour guide, Brian, has locked himself in the toilet.\n\nMargaret from the back seat is quietly planning to take over the coach."
    ),
    "stages": ["senior"],
    "options": [
        {
            "label": "Join the rebellion",
            "key": "join_the_mutiny",
            "description": "Margaret has a plan and a flask.",
            "critical_success": "You and Margaret take over the coach and drive it to the seaside. Fish and chips for all. The best holiday of your life.",
            "success": "The rebellion works. Brian is thrown out of power and the tour visits a real garden at last.",
            "mild_success": "The rebellion gets halfway before everyone needs a nap. You see one nice hedge.",
            "mild_failure": "Margaret takes the credit and you're blamed for the flask.",
            "failure": "The rebellion fails. You spend the rest of the trip in the 'naughty seat' at the front.",
            "critical_failure": "Margaret betrays you to Brian and becomes his deputy. You're banned from the club.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_pensioner_cruise"}]},
                    "success": "Word has got round that you sailed with Big Margaret. Brian surrenders before you've finished standing up.",
                    "failure": "Brian has heard about the cruise and was ready for you. It's the 'naughty seat' for the rest of the trip.",
                }
            ],
        },
        {
            "label": "Drive the coach yourself",
            "conditions": {"experiences": ["driving"]},
            "description": "You drove a milk float once, years ago. How different can it be?",
            "critical_success": "You drive like a professional. Everyone cheers. The coach company offers you a job.",
            "success": "A slightly bumpy ride, but you get everyone to a beautiful garden. Heroic.",
            "mild_success": "You get there, though you take a few hedges with you.",
            "mild_failure": "You go round a roundabout eleven times before Margaret takes the wheel.",
            "failure": "You drive the coach into a duck pond. The ducks are furious.",
            "critical_failure": "You take a very sharp bend at fifty miles an hour while explaining the history of the milk float.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Took the wheel of a mystery coach tour with far too much confidence",
        },
        {
            "label": "Talk Brian out of the toilet",
            "key": "coax_brian_out_of_the_toilet",
            "description": "Kindness. And a custard cream.",
            "critical_success": "Brian comes out, weeps, and gives the best tour of his life. He invites you to his birthday.",
            "success": "Brian comes out after a chat and a biscuit. The tour gets back on track.",
            "mild_success": "Brian comes out, but only to announce lunch at another garden centre.",
            "mild_failure": "Brian won't come out, but he narrates the tour through the door.",
            "failure": "Brian locks you in with him. You spend an hour in a coach toilet.",
            "critical_failure": "Brian escapes through the toilet window and you're named the new tour guide. Nobody listens to you.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Enjoy the garden centre",
            "description": "Honestly, they have good scones.",
            "critical_success": "You win a raffle at the garden centre: a year's supply of scones and a prize-winning rose.",
            "success": "A lovely afternoon of scones and plant browsing. Who needs historic gardens?",
            "mild_success": "Nice scones, though you're told off for sitting on a display bench.",
            "mild_failure": "The garden centre has run out of scones. You buy a gnome out of sadness.",
            "failure": "You get lost in the garden centre maze. The coach leaves without you.",
            "critical_failure": "You're accidentally locked in the garden centre overnight with an angry parrot.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
