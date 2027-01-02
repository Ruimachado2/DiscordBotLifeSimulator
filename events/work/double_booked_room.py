# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_double_booked_room [work/after_work_double_booked_room.py]: pull_rank_politely on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Double-Booked Meeting Room

EVENT = {
    "id": "work_double_booked_room",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Double-Booked Meeting Room",
    "description": (
        "You open the door to Meeting Room Three, which you booked six weeks ago. A team in matching fleeces is already inside, in the middle of a workshop, surrounded by sticky notes. They have also booked the room.\n\nBoth bookings are real. There is one room, and both groups are standing very still."
    ),
    "options": [
        {
            "label": "Suggest sharing the room",
            "description": "Two meetings, one table, plenty of goodwill.",
            "critical_success": "The two meetings merge into one brilliant session and someone senior calls it 'cross-functional'. You get a thank-you email from three directors.",
            "success": "You share the table and the whiteboard pen. Both meetings finish early and everybody feels pleasantly polite.",
            "mild_success": "It's a squeeze and the projector shows two sets of slides at once. You get through it with only a little shouting.",
            "mild_failure": "The fleeces keep talking over you. You leave with half your meeting done and a sticky note on your back.",
            "failure": "Neither group can hear a word. You end up whispering your update to a plant while theirs sings a jingle.",
            "critical_failure": "The shared meeting becomes a shared argument and a screen is knocked to the floor. Facilities send a stern calendar invite.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Hold the meeting in the kitchen",
            "description": "It has chairs and a kettle. Good enough.",
            "critical_success": "The kettle makes everyone relaxed and honest. It's the best meeting of the quarter and someone suggests all of them be held by a sink.",
            "success": "The kitchen meeting is warm, quick and full of biscuits. Decisions are made before the kettle clicks off.",
            "mild_success": "It works, apart from the noisy fridge and a colleague who keeps spilling milk down your back.",
            "mild_failure": "Every ten minutes someone comes in for a yoghurt and has to be allowed to speak.",
            "failure": "Your flip chart gets used as a tray and your quarterly results are served with a smear of jam.",
            "critical_failure": "Someone microwaves fish mid-meeting. The meeting is abandoned, and the smell is found by the cleaners on Monday.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Say politely it's yours",
            "key": "pull_rank_politely",
            "description": "Your booking came first. Technically.",
            "critical_success": "The fleeces apologise and leave, bowing, and you win a reputation as a gentle kind of boss. The room is yours, with a plate of leftover cake.",
            "success": "You point at the time of your booking and they leave politely. A few sticky notes are left behind.",
            "mild_success": "You win the room, but the fleeces glare at you through the glass wall for the whole meeting.",
            "mild_failure": "It turns out their booking was one minute earlier. You apologise with great dignity and nobody believes it.",
            "failure": "Their manager outranks yours and you are shown out of the room, with your own laptop, by a person in a lanyard.",
            "critical_failure": "The fleeces file a formal complaint about 'meeting-room aggression'. You get an email with a stern tone and a smiley.",
            "performance_lost": {"critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"social": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_promotion",
                                "option": "present_a_brilliant_plan",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You mention, lightly, the plan that got you promoted. The fleeces clear out, taking notes.",
                    "mild_success": "The new title gets you the room, but not the good marker.",
                    "failure": "Your new title is one level below their manager's. You leave with your laptop.",
                }
            ],
        },
        {
            "label": "Take it outside",
            "description": "There's a bench by the car park. Fresh air.",
            "critical_success": "The bench meeting is lively, brief and unexpectedly productive. A passing director joins in, and quietly approves your budget.",
            "success": "Fresh air does everybody good. You decide everything in twenty minutes and are back before your tea cools.",
            "mild_success": "It's chilly, but it works. You lose a page of notes to the breeze and decide it wasn't an important one.",
            "mild_failure": "A pigeon takes an interest in your biscuit and everyone forgets what they were talking about.",
            "failure": "It starts to drizzle and your meeting notes turn to soggy mush on the bench.",
            "critical_failure": "A seagull takes the entire agenda, and half your sandwich, and the meeting ends in embarrassed silence.",
            "checks": {"health": 1},
            "effects": {"health": "+XS", "stress": "-XS"},
        },
    ],
}
