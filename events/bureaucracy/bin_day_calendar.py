# The Bin Day Calendar

EVENT = {
    "id": "admin_bin_day_calendar",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Bin Day Calendar",
    "description": (
        "The council has sent a new bin calendar. It has four colours, nine symbols and a footnote that says 'except where Tuesdays fall on a Thursday'.\n\n"
        "Your street's bins are all in the wrong place. Somebody has put a recycling bin outside your front door with a note that reads 'Guess again'."
    ),
    "options": [
        {
            "label": "Study the calendar properly",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_recycling_inspector"}]},
                    "success": "With the inspector's marks still ringing in your ears, you study it until you understand it. You are the only person on the street who does.",
                    "failure": "The more you read, the less it makes sense. Somewhere, a woman in a hi-vis tabard clicks her torch on.",
                }
            ],
            "description": "Highlighter pens. A glass of wine.",
            "critical_success": "You crack the calendar's code and write a clear leaflet for the street. The neighbours cheer you at the next bin day.",
            "success": "After an hour you understand it. You are the only person on the street who does.",
            "mild_success": "You work out three of the four colours. Good enough for this week.",
            "mild_failure": "You work out the colours but not the Tuesdays. The bins are collected on Wednesday.",
            "failure": "The more you read, the less it makes sense. You put out every bin and hope.",
            "critical_failure": "You finally decode the calendar and find it was a pie chart of a pie. You lose an hour and a good deal of faith in the council.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S", "social": "+S"},
            "standing": {"critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Put out everything",
            "description": "Let the council sort it.",
            "critical_success": "Every bin is emptied, as if by magic. A smiling binman gives you a thumbs up and a sticker.",
            "success": "Most things are collected. You get a stern leaflet but no fine.",
            "mild_success": "Half the bins are emptied. The other half are given a note.",
            "mild_failure": "The bin crew take the wrong bin and leave you with a smaller, sadder one.",
            "failure": "The council issues a warning notice. You pin it to the fridge.",
            "critical_failure": "A fine arrives for 'bin enthusiasm'. It is twenty pounds and has a smiley face.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
            "money_lost": {"critical_failure": -20},
        },
        {
            "label": "Phone the council helpline",
            "description": "Hold music will be involved.",
            "critical_success": "You get through in four minutes to a delightful man called Keith, who explains everything and sends a free compost bin.",
            "success": "After forty minutes on hold, a human tells you the answer. It is surprisingly simple.",
            "mild_success": "You get through, learn one fact and are then cut off. It is something.",
            "mild_failure": "The hold music is a whale song. You are on hold for an hour and learn nothing.",
            "failure": "You are transferred six times and finish up with the parks department.",
            "critical_failure": "The helpline asks you to press 7 for 'bins' and then plays you a recording of someone else's bin day, for ever.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "social": "+S", "happiness": "+XS"},
        },
        {
            "label": "Hide the bins in next door's garden",
            "description": "Out of sight, out of mind.",
            "critical_success": "The bins are left there for a week and nobody notices. A small smile spreads across your face.",
            "success": "Your neighbour does not seem to mind and adds a bag of their own. The street is cleaner for it.",
            "mild_success": "A few bags go missing but the rest are fine. It is a victory of sorts.",
            "mild_failure": "The neighbour sees you and says nothing, which is the worst thing they could say.",
            "failure": "The neighbour moves your bins back, with a note. It is a polite note, and it is the worst note.",
            "critical_failure": "A fox tips the bins, the contents spread across the street, and your neighbour films it.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS", "happiness": "+S"},
            "standing": {
                "critical_failure": {"neighbours": "-2"},
                "failure": {"neighbours": "-1"},
                "mild_failure": {"neighbours": "-1"},
                "success": {"neighbours": "+1"},
            },
        },
        {
            "label": "Get the master copy",
            "key": "member_get_the_master_copy",
            "description": "Room 4 has one that makes sense.",
            "critical_success": "The master copy is a beer mat that says 'Mondays'. You tell the whole street and they carry you about.",
            "success": "The real calendar has two colours and no footnotes. Your bins have never been so right.",
            "mild_success": "The master copy's a year old, but most of it holds.",
            "mild_failure": "The master copy has thirteen colours. The public one was the simple version.",
            "failure": "You send the street the Christmas rota by mistake. It's June.",
            "critical_failure": "You spill tea on the only master copy. Nobody in town will ever know a bin day again.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+2",
                },
                "success": {
                    "neighbours": "+1",
                },
                "failure": {
                    "neighbours": "-1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
        },
    ],
}
