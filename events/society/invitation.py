# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_society_invitation [society/after_society_invitation.py]: eat_your_cereal_with_it on a loss (in 2 to 8 days)
#   after_society_invitation_well [society/after_society_invitation_well.py]: eat_your_cereal_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# The Order of the Left Spoon, part one: the invitation. The meetings are
# booked by engine/society.py.

EVENT = {
    "id": "society_invitation",
    "title": "The Order of the Left Spoon",
    "description": "An envelope has been pushed under your door. It was pushed under from the inside.\n\n'You have been chosen by the Order of the Left Spoon. We meet beneath the launderette. Mind your MANNERS: we are very strict about them, and we're not allowed to tell you what they are. For each thing you get wrong we shall TUT. You may come three times. Then the door will be a wall.'\n\nThere's a small left-handed spoon in it.",
    "once": True,
    "weight": 6,
    "options": [
        {
            "label": "Accept",
            "description": "Polish the spoon. Find a hat.",
            "critical_success": "You polish it until you can see your future in it. Your future is wearing a very good hat.",
            "success": "You say yes to the envelope. The envelope seems pleased.",
            "mild_success": "You say yes out loud, to nobody. Somebody says 'good'.",
            "mild_failure": "You polish it so hard that the round end comes off. They'll send another.",
            "failure": "You practise your manners on a neighbour's cat. It tuts.",
            "critical_failure": "You sit on the spoon. It's stuck in your trousers now, for good.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "choice_sets": {"flags": ["society_invited"]},
        },
        {
            "label": "Look up the Order first",
            "description": "The library must have something.",
            "critical_success": "There's one book. Every page is blank except the last, which says 'You're keen. Good.'",
            "success": "You find a photo from 1890: eleven people with spoons, and an empty chair with your coat on it.",
            "mild_success": "The page has been torn out, politely. There's a note saying sorry.",
            "mild_failure": "The book is out. It's been out since before the library was built.",
            "failure": "You ask at the desk. The whole room stops turning pages.",
            "critical_failure": "You look it up, and the Order looks you up. They read out what they found. It takes a while.",
            "critical_failure_effects": {"stress": 30},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "choice_sets": {"flags": ["society_invited"]},
        },
        {
            "label": "Post the spoon back",
            "description": "You're busy enough, and you have enough spoons.",
            "critical_success": "They write back at once: 'Quite right. We'd have said the same.' They enclose a fork.",
            "success": "You post it. There's a tut from the postbox, but only a small one.",
            "mild_success": "It comes back twice, and then it doesn't.",
            "mild_failure": "It comes back. You post it again. You will be doing this every Thursday now.",
            "failure": "It comes back bent, which feels like a message.",
            "critical_failure": "It comes back with six more. They're all left-handed. You can't stir anything.",
            "effects": {"stress": "-S"},
            "choice_sets": {"flags": ["society_declined"]},
        },
        {
            "label": "Eat your cereal with it",
            "description": "It's a perfectly good spoon.",
            "critical_success": "It's the finest bowl of cereal of your life. You hear applause under the floor.",
            "success": "It gives everything a faint taste of candles. You don't mind it.",
            "mild_success": "You're right-handed, so it takes an hour.",
            "mild_failure": "Every mouthful ends up in your left ear.",
            "failure": "The cereal spells out NO.",
            "critical_failure": "The cereal spells out your full name and 'WE SAW THAT'.",
            "effects": {"happiness": "+S"},
            "choice_sets": {"flags": ["society_declined"]},
        },
    ],
}
