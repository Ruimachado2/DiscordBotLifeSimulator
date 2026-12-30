# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_printer_whisperer [work/after_work_printer_whisperer.py]: email_the_report_to_the_caf_down_the_road on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Printer Whisperer

EVENT = {
    "id": "work_printer_whisperer",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Printer Whisperer",
    "description": (
        "The office printer has jammed on page one of your forty-page report. It is flashing a small orange triangle and making a noise like a sad walrus.\n\n"
        "A small crowd has gathered. Nobody touches it. Somebody says it can smell fear."
    ),
    "options": [
        {
            "label": "Open every flap and tray",
            "description": "There is always a jammed bit, somewhere deep inside.",
            "critical_success": "You free a crumpled page from the depths, the printer purrs, and the whole floor applauds. Someone calls you 'Doctor'.",
            "success": "You find the jam, pull it out in one piece and the printer wakes up. You are the hero of the floor.",
            "mild_success": "You clear most of it. The printer prints forty pages, slightly pink.",
            "mild_failure": "You get toner on your sleeve and the printer is still sulking.",
            "failure": "A flap snaps shut on your thumb and the printer prints page one forty times.",
            "critical_failure": "You open the wrong panel and a cloud of black toner covers you, the carpet and a manager's lunch.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Turn it off and on again",
            "description": "The oldest trick in the office.",
            "critical_success": "It reboots, forgives you and prints the report with a small cheerful chime. Everyone claims they were about to try that.",
            "success": "It restarts, the orange triangle goes green and your pages arrive in the right order.",
            "mild_success": "It restarts, prints a test page nobody asked for, then gets on with it.",
            "mild_failure": "It restarts and starts printing someone else's holiday photos.",
            "failure": "It restarts, then jams on the exact same page, with a new and louder noise.",
            "critical_failure": "It restarts and prints a thousand copies of page one, then an error that just says 'Why?'.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_sentient_printer",
                                "option": "kick_it",
                                "outcome": ["loss", "mild_success", "success"],
                            },
                        ],
                    },
                    "success": "The printer sees it's you, remembers the kick and prints your pages at once, very politely.",
                    "mild_success": "It restarts while watching your feet the whole time. Your pages come out, slightly trembling.",
                    "failure": "It restarts, remembers the kick and jams on purpose, on your page, for ever.",
                },
            ],
        },
        {
            "label": "Phone IT",
            "description": "That's what they're there for.",
            "critical_success": "Priya from IT arrives in twelve seconds with a screwdriver, fixes it and gives you a biscuit for your patience.",
            "success": "IT turns up within the hour, shakes the printer gently and it prints. You wait politely.",
            "mild_success": "IT talks you through it on the phone. It is a long call, and it works.",
            "mild_failure": "You are number eleven in the queue for IT and the report is due in ten minutes.",
            "failure": "IT says the printer is 'out of warranty and out of sorts' and will send a ticket in the new year.",
            "critical_failure": "IT closes your ticket as 'resolved' and goes to lunch. The printer is still making the walrus noise.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Email the report to the café down the road",
            "description": "They have a printer and they like you.",
            "critical_success": "The café prints it beautifully and adds a free flat white. Your report has a faint smell of cinnamon, which suits it.",
            "success": "The café prints it, and you walk back with forty warm pages and a flapjack.",
            "mild_success": "It prints, but one page has a small coffee ring that looks suspiciously like a signature.",
            "mild_failure": "The café's printer only does colour, and costs a small fortune per page.",
            "failure": "The café prints only the first ten pages and the rest are a picture of a croissant.",
            "critical_failure": "You email it to the wrong café, and a stranger in Leeds now has your forty-page report on staff morale.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": "-S", "stress": "-S"},
        },
    ],
}
