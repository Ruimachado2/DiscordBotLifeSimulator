# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_fitted_sheet [home_life/after_home_fitted_sheet.py]: roll_it_up_and_shove_it_away on a loss (in 2 to 8 days)
#   after_home_fitted_sheet_well [home_life/after_home_fitted_sheet_well.py]: roll_it_up_and_shove_it_away on a win (in 2 to 8 days)
# --- End of story links ---

# The Fitted Sheet

EVENT = {
    "id": "home_fitted_sheet",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Fitted Sheet",
    "description": (
        "You have decided to fold the fitted sheet properly, like in "
        "the videos. The sheet has decided otherwise.\n\n"
        "After ten minutes it is a lumpy ball with four corners "
        "pointing in four directions, and you are on the floor."
    ),
    "options": [
        {
            "label": "Keep trying to fold it",
            "description": "There must be a trick.",
            "critical_success": "You nail it. A perfect rectangle. You photograph it and consider showing it to people.",
            "success": "After a long fight you produce something that is nearly a square. Close enough.",
            "mild_success": "It is folded, just about, and you hide it at the back of the cupboard.",
            "mild_failure": "It looks folded until you let go. Then it unfolds with a sigh.",
            "failure": "You wrap yourself in it by accident and stay there for a minute, thinking.",
            "critical_failure": "You get tangled in the elastic and pull a muscle in your shoulder trying to get out.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Roll it up and shove it away",
            "description": "Nobody is going to inspect the cupboard.",
            "critical_success": "The ball fits the shelf exactly. You close the door and feel like a master of efficiency.",
            "success": "The cupboard shuts with only a little shoving. Peace.",
            "mild_success": "The cupboard shuts, but pushes back for a few seconds.",
            "mild_failure": "The ball falls out every time you open the door.",
            "failure": "The cupboard bursts open overnight and wakes you up with a thump.",
            "critical_failure": "The entire shelf comes down in the night, bringing every sheet you own and the airing cupboard with it. You are underneath, neatly tucked in, for good.",
            "deadly": "Flattened by a shelf of badly folded bedding",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Ask a relative who can do it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "invent_laundry_folder"}],
                        "not_happened": [
                            {
                                "event": "invent_laundry_folder",
                                "option": "give_it_to_your_most_chaotic_friend",
                            }
                        ],
                    },
                    "mild_success": "Nobody can, but your folding basket has a go and produces an owl.",
                    "success": "The relative consults your folding basket. Between them they manage it. You forget how by Thursday.",
                },
            ],
            "description": "Every family has one.",
            "critical_success": "A passing gran folds it in five seconds, wordlessly, and teaches you the trick. You feel the generations in the room.",
            "success": "They fold it and show you how. You forget the technique by Thursday.",
            "mild_success": "They fold it but will not show you how. A family secret.",
            "mild_failure": "They fold it while telling you the whole time that you are doing it wrong.",
            "failure": "Nobody can do it, and now an argument over the correct method has started.",
            "critical_failure": "A shouting match breaks out over folding, and a long-standing grudge returns from retirement.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Buy a new set and bin the sheet",
            "description": "If it can't be folded, it can leave.",
            "critical_success": "The new set is lovely and soft and half price. You sleep like a king.",
            "success": "The new sheets are crisp and the old one is gone. Justice has been served.",
            "mild_success": "The new sheets are fine, though the colour looked different in the shop.",
            "mild_failure": "The new sheets are a size too small for the mattress. They snap off at night.",
            "failure": "The new sheet is also a fitted sheet, and you have simply brought a second enemy home.",
            "critical_failure": "You buy a very expensive set that turns out to be very scratchy. You sleep in the old sheet.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
