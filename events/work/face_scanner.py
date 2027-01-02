# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_face_scanner [work/after_work_face_scanner.py]: report_it_to_it on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Face Scanner

EVENT = {
    "id": "work_face_scanner",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Face Scanner",
    "description": (
        "The office has installed a facial recognition door. It cheerfully recognises everyone but you, and keeps calling you 'Gerald from Accounts'.\n\n"
        "A queue is forming behind you. The scanner says, in a bright voice, 'Welcome back, Gerald.'"
    ),
    "options": [
        {
            "label": "Try a different face",
            "description": "Smile bigger. Frown. Try your best Gerald.",
            "critical_success": "You get the face just right, the door opens and the scanner says 'Welcome, Gerald'. You are an office legend for a week.",
            "success": "A mildly confident smirk does it. The door opens, and the queue applauds in a tired way.",
            "mild_success": "The door opens on the fifth go. You feel a bit like a chameleon, and a bit sad.",
            "mild_failure": "The scanner says 'Gerald seems unwell' and calls first aid. Nobody comes, thankfully.",
            "failure": "The door stays shut and the scanner starts reading out your pulse. Several colleagues write it down.",
            "critical_failure": "The scanner flags you as an impostor and plays a siren. It takes four people and a clipboard to calm it down.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "+XS", "job_performance": "+S"},
        },
        {
            "label": "Wait for someone to let you in",
            "description": "Look pleasant. Hover. Do not make eye contact with the scanner.",
            "critical_success": "The CEO walks up, holds the door and says nothing. You both pretend it never happened, which feels great.",
            "success": "A colleague lets you in with a sympathetic shrug. You owe them a biscuit, and they know it.",
            "mild_success": "You are let in after ten minutes. Several people say they did not see you, which is a relief.",
            "mild_failure": "You follow close behind someone to get in, and the scanner records this. It says 'Gerald, we saw that'.",
            "failure": "Nobody lets you in. You stand there until the lunch rush and then sneak in with the sandwiches.",
            "critical_failure": "You stand there for ninety minutes. The scanner has started calling you 'Gerald, again'.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "job_performance": "-XS"},
        },
        {
            "label": "Report it to IT",
            "description": "A ticket. A noble thing.",
            "critical_success": "IT fixes it in four minutes and gives you a sticker. The real Gerald is relieved, since he was being locked out too.",
            "success": "The ticket is logged and resolved by the afternoon. You are now recognised, and called 'Please Wait'.",
            "mild_success": "IT says they will look at it soon. The scanner is turned off, which solves the problem for now.",
            "mild_failure": "IT says they have no record of you. You are now locked out of three other systems too.",
            "failure": "IT asks you to turn it off and on again. You do not know which of you they mean.",
            "critical_failure": "IT decides you are the problem and wipes your profile. You are now officially no one, and that has paperwork.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "job_performance": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "declared_dead",
                        ],
                    },
                    "success": "The ticket turns up the problem: you're still on file as dead. IT revives you by lunch, with a form.",
                    "mild_success": "IT finds you listed as deceased, again, and changes it to 'mostly fine'.",
                    "failure": "IT says the system is correct and you are, officially, not coming in.",
                },
            ],
        },
        {
            "label": "Go in through the fire exit",
            "description": "It is open. It is always open. Nobody mentions it.",
            "critical_success": "The fire exit leads straight to your desk. You save eleven minutes a day, and nobody notices for a year.",
            "success": "You slip in and take your seat. The alarm sounds a bit late, but nobody is bothered.",
            "mild_success": "You get in with only a small alarm. Several colleagues pretend they heard nothing.",
            "mild_failure": "The alarm goes off and a fire warden arrives with a hi-vis jacket and a lot of questions.",
            "failure": "The alarm empties the whole building. You stand in the car park with a manager holding a clipboard, and you feel very sorry.",
            "critical_failure": "The whole building evacuates. The scanner thanks Gerald, and wishes him a safe journey home.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
