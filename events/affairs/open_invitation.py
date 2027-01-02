# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_affair_open_invitation [affairs/after_affair_open_invitation.py]: go_home_with_partner on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Hall Pass: in an open relationship, someone new comes along

EVENT = {
    "id": "affair_open_invitation",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"], "flags": ["open_relationship"]},
    "title": "Free to Flirt",
    "description": (
        "Thanks to your open relationship with {partner}, you're allowed to "
        "go on dates. Someone at a friend's party has been looking at you "
        "all evening, and so have their two equally charming friends.\n\n"
        "{partner} gives you a thumbs up from across the room."
    ),
    "options": [
        {
            "label": "Ask one of them out",
            "description": "Just the one. Keep it manageable.",
            "critical_success": "The date goes so well they bring {partner} flowers to say thanks. You have a new lover and everyone is getting along.",
            "success": "They say yes. A week later you're seeing them every Thursday, and {partner} has Thursdays off.",
            "mild_success": "They say yes, if you're happy with every other Tuesday. You now have a lover with a very full diary.",
            "mild_failure": "They say they're 'not really into the whole open thing'. You return to the snacks.",
            "failure": "They say no, and their friends say no on their behalf too, just to be sure.",
            "critical_failure": "They say no, loudly, and ask {partner} if they're blinking for help. The party goes quiet.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "+XS"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
            "sets": {"lovers": "+1"},
        },
        {
            "label": "Ask all of them out",
            "description": "Go big. Your diary can cope. Can it?",
            "critical_success": "They all say yes, though the third only wants to organise the timetable. A whole group chat is made in your honour. You have two new lovers and a timetable in a plastic cover.",
            "success": "Somehow, two of them say yes. You buy a bigger calendar on the way home.",
            "mild_success": "Two say yes, though one of them insists on Wednesdays, which were {partner}'s. Delicate negotiations begin.",
            "mild_failure": "They confer in the kitchen and decide, as a group, no.",
            "failure": "They decide, as a group, no, and then all ask {partner} out instead.",
            "critical_failure": "They form a group chat about you. It is not a fan club. Somebody makes a meme.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "+M"},
            "failure_effects": {"happiness": -20, "social": "-M"},
            "sets": {"lovers": "+2"},
        },
        {
            "label": "Go home with {partner}",
            "description": "Open doesn't mean you have to walk through it.",
            "critical_success": "You and {partner} leave early and have the kind of night you used to have when you first met.",
            "success": "You and {partner} share the leftover sausage rolls on the way home. Perfect.",
            "mild_success": "You go home together. {partner} falls asleep on the sofa, but it's nice anyway.",
            "mild_failure": "You go home together, and spend the evening wondering what might have been.",
            "failure": "You go home together and argue about why you didn't go on a date when you could.",
            "critical_failure": "On the way home {partner} admits they were rather hoping for a night to themselves.",
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Close the relationship again",
            "description": "Actually, you'd rather it was just you two.",
            "critical_success": "{partner} is delighted. You tear up the rules together and frame the napkin.",
            "success": "{partner} agrees happily. It's just the two of you again.",
            "mild_success": "{partner} agrees, a little wistfully. It's just the two of you again.",
            "mild_failure": "{partner} says they'd like to keep things open, thanks. Things stay open.",
            "failure": "{partner} says no, things stay open, and they have a date on Friday.",
            "critical_failure": "{partner} says no, and announces they've been seeing three people since March.",
            "conditions": {"lovers": {"max": 0}},
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-open_relationship"]},
        },
    ],
}
