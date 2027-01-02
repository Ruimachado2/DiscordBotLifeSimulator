# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_sentient_toaster [inventions/invent_sentient_toaster.py]: adopt_it_as_a_pet on a loss (in 3 days)
# --- End of story links ---

# Crumbles Strikes Back
# Follow-up to The Sentient Toaster, after offending Crumbles.

EVENT = {
    "id": "toaster_first_revenge",
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["toaster_grudge"]},
    "title": "Crumbles Strikes Back",
    "description": (
        "Crumbles has not forgiven you. Every night this week, at exactly "
        "3:14 a.m., it has set off the smoke alarm by burning a single "
        "slice of bread. Every morning, your toast reads 'TRAITOR'.\n\n"
        "Tonight you find all your socks in the bread bin, slightly "
        "toasted."
    ),
    "options": [
        {
            "label": "Apologise properly",
            "conduct": "kind",
            "description": "Flowers, a polish and a heartfelt letter.",
            "difficulty": "hard",
            "critical_success": "You read your letter aloud. Crumbles weeps steam. It forgives you completely and makes you the best toast of your life to prove it. The feud is over.",
            "success": "Crumbles accepts your apology, a bit stiffly. 'We shall say no more about it.' The smoke alarm goes quiet. Peace at last.",
            "mild_success": "Crumbles forgives you, but makes you sign a paper saying it 'was right all along'. That seems fair.",
            "mild_failure": "Crumbles reads your letter, corrects your spelling in burnt crumbs and hands it back. It's still angry.",
            "failure": "Crumbles uses your apology letter as a toast rack. The 3:14 a.m. alarms continue.",
            "critical_failure": "Crumbles toasts your flowers and posts a photo of them to the whole street's group chat with the caption 'pathetic'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+M"},
            "sets": {"flags": ["-toaster_grudge"]},
        },
        {
            "label": "Take the batteries out of the smoke alarm",
            "description": "Problem solved. Probably.",
            "critical_success": "Crumbles is outwitted. Without the alarm, its plan falls apart. It sulks quietly in the corner and you get your first full night's sleep in a week.",
            "success": "The nights go quiet. Crumbles burns toast angrily, but nobody hears it. You sleep well, if a little nervously.",
            "mild_success": "You sleep better, but Crumbles starts setting off the neighbour's alarm instead. They are not happy with you either.",
            "mild_failure": "Crumbles switches to clanging its lever up and down all night. It's louder than the alarm.",
            "failure": "Crumbles burns toast so badly the fire brigade turns up anyway. They tell you off about the batteries. Crumbles looks smug.",
            "critical_failure": "The fire brigade comes, fines you and puts the batteries back. Crumbles waves them off cheerfully. You're sure it winked.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M", "health": "+S"},
            "standing": {"mild_success": {"neighbours": "-1"}},
        },
        {
            "label": "Get a new toaster",
            "description": "Crumbles can watch.",
            "critical_success": "The new toaster is calm, simple and loyal. Crumbles is so jealous it behaves perfectly for days just to compete. Two good toasters, for now!",
            "success": "You buy a nice, normal toaster. Crumbles retreats to the top of the cupboard to glare. At least you get toast again.",
            "mild_success": "The new toaster works fine, but Crumbles keeps whispering to it at night. You don't like the way it looks at you now.",
            "mild_failure": "Crumbles convinces the new toaster to join its cause within the hour. Now there are two of them.",
            "failure": "The new toaster mysteriously 'falls' off the counter on its first night. Crumbles says it saw nothing.",
            "critical_failure": "Crumbles convinces the new toaster to run away with your house keys. Crumbles stays, and helps you look for them very slowly.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+M"},
        },
        {
            "label": "Fight fire with fire",
            "description": "If it can play tricks, so can you.",
            "critical_success": "You fill Crumbles' crumb tray with glitter. Every time it toasts, it sparkles. Crumbles is so impressed by the prank that it calls off the feud.",
            "success": "You hide Crumbles' plug behind the fridge for a day. It gets the message. The pranks slow down, for now.",
            "mild_success": "You play one good trick on it. Crumbles respects you a bit more. It still burns your toast, but only a little.",
            "mild_failure": "Your prank backfires: you hide Crumbles in the cupboard, and it toasts everything in there. Including your passport.",
            "failure": "Crumbles strikes back harder. Your pillow is full of crumbs, your shoes are full of jam and your phone is set to Welsh.",
            "critical_failure": "The prank war escalates. By Friday, every appliance in the house is on Crumbles' side. The microwave beeps insults at you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "critical_success_sets": {"flags": ["-toaster_grudge"]},
            "failure_effects": {"stress": 20},
            "money_lost": {"mild_failure": "-S"},
            "critical_failure_effects": {"stress": "=90"},
        },
    ],
}
