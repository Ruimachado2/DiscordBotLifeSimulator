# The Printer Has Opinions

EVENT = {
    "id": "work_sentient_printer",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Printer Has Opinions",
    "description": (
        "The office printer has become self-aware. It has not used this gift for good. "
        "It now refuses to print anything it finds 'derivative', and it has jammed on "
        "your report three times while making a low, judgemental hum.\n\n"
        "Your deadline is in twenty minutes."
    ),
    "options": [
        {
            "label": "Flatter the printer",
            "description": "Tell it its toner looks lovely today.",
            "critical_success": "The printer is so touched it prints your report in full colour, binds it and adds a tasteful foreword. Your manager weeps.",
            "success": "The printer purrs and prints your report perfectly. It also prints a small heart at the bottom. You decide not to mention it.",
            "mild_success": "The printer prints your report, but only after you compliment its paper tray for eleven minutes. Colleagues stare.",
            "mild_failure": "The printer sees through your flattery and prints your report in a font called 'Disappointment Sans'.",
            "failure": "The printer is insulted by your tone. It prints three hundred copies of your browser history and staples them to the noticeboard.",
            "critical_failure": "The printer falls in love with you. It now refuses to print for anyone else, and HR wants a word about the 'relationship'.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "pet_toaster",
                        ],
                    },
                    "success": "You mention that Crumbles, your toaster, speaks highly of it. The printer blushes toner and prints your report perfectly.",
                    "mild_success": "Crumbles's name opens doors. The printer prints your report, apart from one page it felt strongly about.",
                    "failure": "You mention your toaster. The printer has views about toasters. Three hundred of them, double-sided.",
                },
                {
                    "conditions": {
                        "rep": {
                            "appliances": {
                                "min": 4,
                            },
                        },
                    },
                    "success": "It has heard about you from the other appliances. It prints your report before you've asked, with a small heart.",
                    "mild_success": "Your good name among appliances gets you most of the report.",
                },
            ],
        },
        {
            "label": "Handwrite the whole report",
            "description": "Who needs machines? You have a biro.",
            "critical_success": "Your handwriting is so beautiful the board frames the report. A calligraphy society sends you a fan letter.",
            "success": "You finish with a minute to spare. Your manager calls it 'refreshingly analogue' and gives you a gold star sticker.",
            "mild_success": "You finish on time, but the last page is mostly arrows and the word 'etc'. It's accepted, with a sigh.",
            "mild_failure": "Your hand cramps into a claw on page two. The rest of the report is dictated to a colleague who can't spell 'quarterly'.",
            "failure": "Your handwriting is so bad the report is mistaken for a ransom note. Security escorts you to a quiet room.",
            "critical_failure": "The biro explodes in your top pocket. You present the report blue from the neck down, like a disappointing smurf impersonator.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Kick it",
            "conduct": "selfish",
            "description": "The oldest repair technique in the book.",
            "critical_success": "One perfect kick and the printer's sentience drains away with a sad beep. It prints your report and, briefly, a thank-you note.",
            "success": "The printer coughs out your report, then a small cloud of toner, then silence. Respect has been established.",
            "mild_success": "The report comes out, along with a strongly worded complaint addressed to your shoe.",
            "mild_failure": "You stub your toe. The printer prints a picture of you crying and pins it to the fridge.",
            "failure": "The printer kicks back. You didn't know it had legs. Nobody did. You limp to the meeting empty-handed.",
            "critical_failure": "The printer files a grievance with HR. It wins. You are moved to a desk next to the bins, facing the wall.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Crawl inside to fix the jam",
            "description": "Into the paper tray. Into the dark.",
            "critical_success": "Deep inside you find the jam, a lost stapler, a sandwich from 2009 and the printer's soul. You fix all four and emerge a hero.",
            "success": "You wriggle in, yank out a crumpled memo and the printer bursts back into life. The office applauds your bravery.",
            "mild_success": "You clear the jam but come out warm, flat and slightly laminated. The report prints fine.",
            "mild_failure": "You get stuck at the hips. The fire brigade free you with butter. Your report is still jammed.",
            "failure": "The rollers grab your tie and feed you through double-sided. You come out the other end bruised and collated.",
            "critical_failure": "The printer swallows you whole and prints you out as three hundred A4 sheets. The office has a long weekend putting you back together.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+S", "happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Swallowed by the office printer during a paper jam",
        },
    ],
}
