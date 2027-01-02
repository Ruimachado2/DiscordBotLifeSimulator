# The Reset Button

EVENT = {
    "id": "time_reset_button",
    "weight": 0.5,
    "title": "The Reset Button",
    "description": (
        "A big red button has appeared on your kitchen counter. It wasn't "
        "there last night. It is labelled 'RESET' in very serious letters, "
        "and underneath, in smaller letters, 'probably'.\n\n"
        "It ticks gently. The toaster seems frightened of it."
    ),
    "options": [
        {
            "label": "Press it",
            "description": "That's what buttons are for.",
            "critical_success": (
                "Click. Time rewinds to the best morning of your life. "
                "Your body is fresh, your mood is perfect and your worries "
                "have been reset to zero. You whistle all day."
            ),
            "success": (
                "Click. The morning rewinds ten minutes and you get to redo "
                "breakfast properly. You feel rested and cheerful."
            ),
            "mild_success": (
                "Click. Only the kettle resets. It boils again. Still, it's a nice cup of tea."
            ),
            "mild_failure": (
                "Click. Your phone resets to factory settings, and so does "
                "your bank app, which sends you a small fee."
            ),
            "failure": (
                "Click. The button charges you a 'reset fee' and resets "
                "nothing. A receipt prints out of the toaster."
            ),
            "critical_failure": (
                "Click. The universe restores you to factory settings. Your "
                "mood, your health, your brain, your friends and your "
                "worries all snap to a perfectly average fifty. You are "
                "now the most medium person alive."
            ),
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S"},
            "critical_success_effects": {"health": "=100", "happiness": "=100", "stress": "=0"},
            "critical_failure_effects": {
                "happiness": "=50",
                "health": "=50",
                "intelligence": "=50",
                "social": "=50",
                "stress": "=50",
            },
            "text_variants": [
                {
                    "conditions": {"flags": ["time_traveller"]},
                    "success": "Click. You've had a microwave do this to you, so you're braced. You redo breakfast properly and feel cheerful.",
                    "failure": "Click. Nothing resets, and you're charged a fee. The microwave would at least have had the manners to ding.",
                },
            ],
        },
        {
            "label": "Press it twice, really fast",
            "description": "Double reset. Double value.",
            "critical_success": (
                "Click-click. Reality hiccups and drops you into a parallel "
                "universe where you invested in something brilliant years "
                "ago. Your bank account is suddenly enormous."
            ),
            "success": (
                "Click-click. You live yesterday again, knowing what you know now, and do brilliantly in every conversation. You feel like a genius."
            ),
            "mild_success": (
                "Click-click. You remember every answer to last night's "
                "pub quiz. Half useful, half smug."
            ),
            "mild_failure": (
                "Click-click. You get déjà vu every time you open a door. Every door."
            ),
            "failure": (
                "Click-click. Your morning plays twice, including stubbing your toe. Twice."
            ),
            "critical_failure": (
                "Click-click. Your brain resets to the factory version. "
                "You've forgotten how doors, spoons and Tuesdays work. You "
                "relearn the kettle by trial and error."
            ),
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "critical_success_effects": {"money": 2000},
            "critical_failure_effects": {"intelligence": "=5"},
        },
        {
            "label": "Unplug it",
            "description": "It's not plugged in. Unplug it anyway.",
            "critical_success": (
                "You pull the plug and the button sighs, shrinks and "
                "vanishes. A strange peace fills the house. Every worry you "
                "had has quietly left with it."
            ),
            "success": (
                "You find a tiny plug on the back and pull it. The ticking "
                "stops. You feel calm and quite clever."
            ),
            "mild_success": ("The ticking slows to a polite tock. Good enough. Half a victory."),
            "mild_failure": (
                "There's no plug. You spend an hour looking for one and find a lost sock instead."
            ),
            "failure": (
                "You unplug the toaster by mistake. The button keeps ticking. "
                "The toaster is offended."
            ),
            "critical_failure": (
                "Unplugging it resets only your mood. You are now "
                "inexplicably sad about a sandwich you had in 2009."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "critical_success_effects": {"stress": "=0"},
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Sell it online",
            "description": "'Button. Resets things. No returns.'",
            "critical_success": (
                "A billionaire buys it for a ridiculous sum, says 'finally' "
                "and presses it on the doorstep. They vanish. The money "
                "stays. You decide not to ask questions."
            ),
            "success": (
                "A collector buys it and pays well. They carry it away like "
                "a bomb, which may be accurate."
            ),
            "mild_success": (
                "It sells for a fair price, minus postage, which is "
                "expensive for something that ticks."
            ),
            "mild_failure": (
                "The buyer presses it before paying. The sale resets. So does the listing."
            ),
            "failure": (
                "Nobody believes the listing. You get forty messages asking "
                "if it also resets ex-partners."
            ),
            "critical_failure": (
                "The buyer presses it during the handover. You both lose a "
                "week. You're not sure which week, but your calendar is a "
                "mess and your inbox is furious."
            ),
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "critical_success_effects": {"money": 1500},
            "critical_failure_effects": {"stress": 25},
        },
    ],
}
