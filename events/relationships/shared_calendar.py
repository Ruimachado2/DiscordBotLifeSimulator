# The Shared Calendar

EVENT = {
    "id": "rel_shared_calendar",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Shared Calendar",
    "description": (
        "You and {partner} have a shared calendar, and it has become a battlefield. Your dentist appointment is marked 'boring'. {partner}'s pottery night is marked 'SACRED' in capital letters, with a small flame.\n\n"
        "Tonight they have both been booked for the same hour. One of you has to move."
    ),
    "options": [
        {
            "label": "Move your appointment",
            "description": "Be the bigger person. Eat the cancellation fee.",
            "critical_success": "{partner} is so moved that they cancel the pottery and cook you dinner. The calendar entry becomes 'US'.",
            "success": "{partner} is touched. They rearrange their week to make it up to you.",
            "mild_success": "You move it. {partner} says thank you and, to be fair, means it.",
            "mild_failure": "You move it, and then {partner} moves theirs as well. You end up in a calendar loop.",
            "failure": "You move it, and {partner} does not notice you did. You feel invisible.",
            "critical_failure": "You move it to the same night as {partner}'s mother's birthday. Nobody has marked that one.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "money": "-XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wait_dentist_fish"}]},
                    "success": "{partner} knows you hate to keep that fish waiting, and is touched that you moved it anyway.",
                },
            ],
        },
        {
            "label": "Ask {partner} to move theirs",
            "description": "Pottery is surely flexible.",
            "critical_success": "{partner} laughs, says yes, and swaps nights with a friend, who does not mind at all.",
            "success": "{partner} agrees with only a small sigh, and you owe them a favour.",
            "mild_success": "{partner} moves it but writes 'COMPROMISE' in red pen.",
            "mild_failure": "{partner} says it cannot be moved because the pots have to go in the big oven. You do not know why that matters.",
            "failure": "A long conversation about what the word 'sacred' means. You lose.",
            "critical_failure": "{partner} deletes the dentist entry. The calendar now says you have never had teeth.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Go to both",
            "description": "Dentist at six, pottery at six-thirty. Be brave.",
            "critical_success": "You make both, with a numb face and a handmade mug. {partner} cries with pride.",
            "success": "You sprint between the two and make both. Your mouth is numb and your mug is lopsided.",
            "mild_success": "You make most of both. The dentist is annoyed and so is the kiln.",
            "mild_failure": "You make the pottery, but the teeth will have to wait.",
            "failure": "You arrive at pottery with a numb face and mumble through the whole class.",
            "critical_failure": "You get confused and sit in the wrong chair at the dentist's. It is a stranger's pottery wheel.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "+S"},
        },
        {
            "label": "Make a colour-coded system",
            "description": "Red for sacred, green for boring. Peace through highlighters.",
            "critical_success": "The system is so beautiful that {partner} frames it. The calendar is now a work of art, and neither of you ever double-books again.",
            "success": "The colours work. For the first time in months, you both know where you are.",
            "mild_success": "It almost works. The purple entries remain a mystery.",
            "mild_failure": "There is a lengthy argument about whether 'dinner' is orange or yellow.",
            "failure": "{partner} secretly adds a new colour called 'Whatever'. It is used for everything.",
            "critical_failure": "The calendar crashes and both of you are now marked as 'unavailable' until March.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rel_forgotten_anniversary"}]},
                    "success": "Your anniversary goes in first, in three colours, with alarms. Nobody is ever caught empty-handed again.",
                    "failure": "{partner} adds a colour called 'Things You Forgot' and puts the anniversary in it, every year, until 2090.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "social": "+S"},
        },
    ],
}
