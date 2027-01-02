# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   shave_still_there [close_shaves/still_there.py]: any option except put_it_out_of_your_mind on a loss (in 7 days); put_it_out_of_your_mind (in 7 days), if its conditions hold
# --- End of story links ---

# The chance to put a close shave right. Booked by engine/mishaps.py.

ANY_FORM = ["human", "werewolf", "vampire", "frog", "zombie", "miniature"]

EVENT = {
    "id": "shave_morning_after",
    "followup_only": True,
    "forms": ANY_FORM,
    "conditions": {"flags": ["on_borrowed_time"]},
    "title": "That Was Meant for You",
    "description": (
        "You nearly died. You keep thinking about it, and it keeps missing you by the same small amount. People say you were lucky.\n\nIt didn't feel like luck. It felt like something **clearing its throat**. Whatever it was, it will try again one night, unless you deal with it first."
    ),
    "options": [
        {
            "label": "Take no chances for a week",
            "description": "Helmet indoors. Soup only. Success and it's over.",
            "critical_success": "You spend a week wrapped in a blanket, looking both ways. On Sunday you feel something give up and go away. You're rather proud of the helmet.",
            "success": "A very dull week goes by without incident. By the end of it the feeling's gone, and you've finished a jigsaw.",
            "mild_success": "You look up before every doorway. It's tiring, but whatever it was seems to have lost interest.",
            "mild_failure": "You're so busy looking up that you walk into three people. The feeling's still there on Sunday.",
            "failure": "You jump at everything, including soup. All that care has only made you easier to find.",
            "critical_failure_effects": {"health": -25},
            "critical_failure": "The helmet slips over your eyes at the top of a hill. You're bruised all over, and somewhere, something is taking notes.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "sets": {"flags": ["-on_borrowed_time"]},
            "failure_followup": {"event": "shave_still_there", "in_days": 7},
        },
        {
            "label": "Leave something out for Grizelda",
            "description": "A small grudge, perhaps. A large biscuit, to be safe.",
            "critical_success": "The biscuit's gone by morning. In its place is a note: 'Wasn't me. Had a word, though.' You feel lighter all day.",
            "success": "The plate's been licked clean, and the feeling's gone with the crumbs.",
            "mild_success": "Half the biscuit's gone. Half the bad feeling goes too, and the other half gets bored and follows it.",
            "mild_failure": "The biscuit's been moved an inch to the left. You don't know what that means, and it doesn't feel finished.",
            "failure": "It rains on the biscuit. Nobody comes. It's a long night.",
            "critical_failure": "A note on the plate: 'Not my department.' It's underlined twice. She's kept the plate.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"flags": ["-on_borrowed_time"]},
            "failure_followup": {"event": "shave_still_there", "in_days": 7},
            "choice_sets": {"rep": {"goddess": "+1"}},
        },
        {
            "label": "Go back and stare it down",
            "description": "Same place, same time, arms crossed.",
            "critical_success": "You stand exactly where it happened and say, quite loudly, 'Well?' Nothing dares. You walk home about a foot taller.",
            "success": "You stand there for an hour. Something looks at you, thinks it over and blinks first.",
            "mild_success": "You stand there until your knees shake, and then a bit longer. It's enough. Just.",
            "mild_failure": "You last four minutes. It lasts five.",
            "failure": "You go back, and it very nearly happens again, in exactly the same way. It's enjoying this.",
            "critical_failure": "It has another go there and then. You live, but you leave a shoe behind and some of your nerve in it.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25, "stress": 20},
            "sets": {"flags": ["-on_borrowed_time"]},
            "failure_followup": {"event": "shave_still_there", "in_days": 7},
        },
        {
            "label": "Forget about it",
            "key": "put_it_out_of_your_mind",
            "description": "It's probably nothing. It'll still be there, though.",
            "critical_success": "You forget it so thoroughly that you have a lovely day. It hasn't forgotten you.",
            "success": "You get on with things. It's a nice enough day, if you don't look up.",
            "mild_success": "You hum loudly whenever you think of it. You hum a lot.",
            "mild_failure": "You put it out of your mind, and it lets itself back in.",
            "failure": "You don't sleep. Every small noise sounds like a piano about to fall on you.",
            "critical_failure": "You tell everyone that it was nothing. Your voice goes up at the end every time, and nobody'll stand next to you.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "shave_still_there", "in_days": 7},
            "failure_followup": {"event": "shave_still_there", "in_days": 7},
        },
    ],
}
