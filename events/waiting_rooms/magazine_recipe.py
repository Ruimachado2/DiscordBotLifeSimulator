# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_lemon_tart [waiting_rooms/lemon_tart.py]: finish_tearing_it_out on a win (in 2 days)
# --- End of story links ---

# Spring 1997

EVENT = {
    "id": "wait_magazine_recipe",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Spring 1997",
    "description": "The only magazine in the GP's waiting room is from spring 1997. There's a recipe for a lemon tart, and someone has almost torn it out.",
    "options": [
        {
            "label": "Finish tearing it out",
            "description": "They didn't want it enough.",
            "critical_success": "The tart is the finest thing you've ever made. The page was clearly waiting for you.",
            "success": "A clean tear and a very nice tart later on.",
            "mild_success": "You get the recipe, minus the oven temperature.",
            "mild_failure": "The receptionist looks up at the exact moment of the rip.",
            "failure": "You're made to tape it back in while the room watches.",
            "critical_failure": "The magazine comes to pieces. Twenty-nine years of gossip cover the floor.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wait_lemon_tart", "outcome": "win"}]},
                    "success": "The last tart was such a success that you take the pudding page too, very cleanly.",
                    "failure": "The receptionist has heard about your tart, and has had her eye on you since you sat down.",
                },
            ],
        },
        {
            "label": "Memorise it",
            "description": "Use your head. Leave the page.",
            "critical_success": "Every gram is lodged in your mind for good. You could recite it at weddings.",
            "success": "You've got it, and you have nothing to feel guilty about.",
            "mild_success": "You've got the pastry. You'll have to guess the filling.",
            "mild_failure": "You're called in halfway through and lose the lot.",
            "failure": "You remember it wrong and buy a great many leeks.",
            "critical_failure": "You repeat it aloud so long that the doctor asks if anything else is troubling you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Do the quiz instead",
            "description": "Which pop star from long ago are you?",
            "critical_success": "You're 'mostly the fun one', and you've never felt so understood.",
            "success": "A good result. You walk in to see the doctor beaming.",
            "mild_success": "Someone already did it in biro. You agree with most of their answers.",
            "mild_failure": "You're 'the sensible one'.",
            "failure": "You're 'the one who left the band'.",
            "critical_failure": "You add it up so badly that you get a result that only says 'get help'.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
        },
    ],
}
