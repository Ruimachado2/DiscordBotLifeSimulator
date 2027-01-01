# The Curfew Presentation

EVENT = {
    "id": "rebel_curfew_presentation",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "title": "The Curfew Presentation",
    "description": (
        "As of this week your curfew is 9pm. Your friends' are all 11. You have made a "
        "slideshow called 'Why I Should Stay Out Later: A Case Study', with "
        "pie charts.\n\n"
        "Your parents are sitting on the sofa with tea. Your dad has brought a "
        "clipboard, which is worrying."
    ),
    "options": [
        {
            "label": "Present with total confidence",
            "description": "The pie charts speak for themselves.",
            "critical_success": "Your parents are so impressed they give you 10pm and ask if you do corporate work. Dad keeps the clipboard as a souvenir.",
            "success": "You win a nine-thirty curfew and a nod from your mum. The pie charts did it.",
            "mild_success": "You get fifteen extra minutes and a note to 'be in earlier on school nights'.",
            "mild_failure": "Dad points out that one pie chart adds up to 130 per cent. Your credibility dips a little.",
            "failure": "Your parents ask follow-up questions you have not planned for. You say 'because' a lot.",
            "critical_failure": "The projector breaks, the laptop crashes and your browser history appears on the big screen. The curfew is now 8pm.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rebel_dog_lawyer"}]},
                    "success": "No dog this time. You've learned from the tribunal, and the pie charts win you a nine-thirty curfew and a nod from your mum.",
                    "mild_success": "It goes well, apart from your dad asking if 'counsel' will be joining us. Biscuit looks up hopefully.",
                    "failure": "Your dad opens the file from the last tribunal. It has tabs. You say 'because' a lot.",
                }
            ],
            "critical_failure_effects": {"stress": "=100"},
        },
        {
            "label": "Skip the slides and beg",
            "description": "Pure emotion.",
            "critical_success": "You do a speech so heartfelt Mum is sniffing. You get 10pm and a hug and some biscuits.",
            "success": "They give in after ten minutes of pleading, partly to make the noise stop.",
            "mild_success": "You get thirty minutes extra on weekends only. It's something.",
            "mild_failure": "Your parents look at each other and you can tell the answer is already no.",
            "failure": "Begging goes on a bit long. Dad quietly writes 'dramatic' on the clipboard.",
            "critical_failure": "You cry and your little brother films it. It is still on the family group chat.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Bribe them with washing up",
            "description": "A fair trade, surely.",
            "critical_success": "You wash up so well your parents offer 10pm and a pay rise. The plates sparkle.",
            "success": "You scrub the whole kitchen and they extend your curfew by half an hour.",
            "mild_success": "You do the dishes and they say they will think about it. A promising sign.",
            "mild_failure": "You wash up, but break a plate. The extra time is cancelled out by the plate.",
            "failure": "You flood the kitchen with suds. The curfew stays at nine and the floor is wet.",
            "critical_failure": "You break the good teapot. The curfew is now eight and you are doing washing up until summer.",
            "checks": {"fitness": 1, "social": 1},
            "money_lost": {"critical_failure": "-XS", "mild_failure": "-XS"},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Accept nine o'clock",
            "description": "Maybe they have a point.",
            "critical_success": "Your parents are so touched by your maturity that you get 9.30 anyway, plus a milkshake.",
            "success": "You accept the curfew gracefully and Mum makes cocoa. It is oddly nice.",
            "mild_success": "You go to bed on time and sleep like a log. Annoyingly well.",
            "mild_failure": "You accept the curfew, then lie awake imagining what your friends are doing.",
            "failure": "Your friends are doing something wonderful and you hear about it all week.",
            "critical_failure": "Your friends make a group photo of the night with a gap that is exactly your shape. It is the profile picture for a month.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "-XS"},
        },
    ],
}
