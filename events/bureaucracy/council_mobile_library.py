# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_mobile_library [bureaucracy/after_council_mobile_library.py]: borrow_as_much_as_you_can on a loss (in 2 to 8 days)
#   after_council_mobile_library_well [bureaucracy/after_council_mobile_library_well.py]: borrow_as_much_as_you_can on a win (in 2 to 8 days)
# --- End of story links ---

# The mobile library

EVENT = {
    "id": "council_mobile_library",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council's Mobile Library",
    "description": "The council's mobile library has parked across the end of your road. The librarian says the van may not last much longer: unless enough people borrow something today, the town hall will sell it.",
    "options": [
        {
            "label": "Borrow as much as you can",
            "description": "Your arms are the limit.",
            "critical_success": "You borrow so many that the van rises an inch on its springs. The council renews it for ten years.",
            "success": "A great wobbly armful. The numbers are up and the van is safe.",
            "mild_success": "You manage a fair stack and drop half of it in a puddle, though the important half is dry.",
            "mild_failure": "You borrow twelve books on the same type of drainage by mistake. They count, just.",
            "failure": "The stack goes over in the doorway and you're asked, in a whisper, to stop helping.",
            "critical_failure": "You're found to have a book from another county. The van is held for questioning.",
            "conduct": "kind",
            "effects": {"intelligence": "+M", "happiness": "+XS"},
        },
        {
            "label": "Read something on the step",
            "description": "One good chapter.",
            "critical_success": "You find the exact book you loved as a small child. You have to have a little sit down.",
            "success": "A lovely hour with a mystery set in a garden centre.",
            "mild_success": "A decent chapter. The ending has been torn out.",
            "mild_failure": "The only book left is about the history of the council's car parks.",
            "failure": "The van drives off with you still on the step, reading.",
            "critical_failure": "You sneeze into a rare local pamphlet and it comes to pieces.",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Round up the whole street",
            "description": "Knock on every door.",
            "critical_success": "The queue goes round the corner. Mayor {mayor} turns up for a photograph and is made to borrow a western.",
            "success": "Enough people come out. There's a cheer when the date stamp runs out of ink.",
            "mild_success": "A few turn up, mostly to use the step as somewhere to chat.",
            "mild_failure": "Two come. One wants to return a video.",
            "failure": "Doors stay shut. You can see curtains moving.",
            "critical_failure": "You wake a night worker, who says things too rude to repeat.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
        {
            "label": "Write to the mayor",
            "description": "In your best handwriting.",
            "critical_success": "Your letter is read out in full at the town hall. The van gets a new coat of paint and your sentence on the side.",
            "success": "Mayor {mayor} writes back kindly and finds the money.",
            "mild_success": "You receive a signed photograph of Mayor {mayor} and a vague promise.",
            "mild_failure": "The reply thanks you for your views on bins.",
            "failure": "The letter goes unanswered.",
            "critical_failure": "You spell Mayor {mayor}'s name wrong. Very wrong. The reply is one line long.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
    ],
}
