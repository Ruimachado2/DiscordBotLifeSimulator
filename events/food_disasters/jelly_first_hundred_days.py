# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_canteen_jelly [food_disasters/canteen_jelly.py]: become_its_campaign_manager on a win (in 5 to 14 days)
# --- End of story links ---

# The jelly you got elected wants a word about its first hundred days.

EVENT = {
    "id": "food_jelly_first_hundred_days",
    "title": "The Jelly's First Hundred Days",
    "stages": ["teen"],
    "once": True,
    "after": {
        "event": "food_canteen_jelly",
        "option": "become_its_campaign_manager",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "description": "President Jelly has summoned you to the store cupboard, its office. Since your campaign, every lunch is pudding, the maths block is shaded green and the head teacher is looking tired. 'Manager,' it wobbles. 'What now?'",
    "options": [
        {
            "label": "Draft it a sensible policy",
            "description": "Less pudding, more vegetables.",
            "critical_success": "Your policy is so good the head teacher copies it. The jelly gets the credit and you get a week of early lunches.",
            "success": "A balanced timetable and one green vegetable. The school survives.",
            "mild_success": "It accepts half. Fridays are still all jelly.",
            "mild_failure": "It reads the page by sitting on it. The page is now lime.",
            "failure": "In assembly, it says you don't believe in pudding.",
            "critical_failure": "It dissolves the student council, literally.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Write its speech",
            "description": "Wobble, pause, wobble.",
            "critical_success": "The hall gives it a standing ovation and several people cry into their trays.",
            "success": "A rousing speech. Nobody understands it, everyone claps.",
            "mild_success": "It reads your stage directions out loud.",
            "mild_failure": "It melts slightly under the stage lights and loses the end.",
            "failure": "It goes off script and declares war on custard.",
            "critical_failure": "The speech is so warm that the speaker turns to juice.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
        {
            "label": "Resign from the campaign",
            "description": "You have exams.",
            "critical_success": "It gives you a small green medal and a heartfelt wobble. It tastes of lime.",
            "success": "It accepts, sadly, and gives your job to a trifle.",
            "mild_success": "You leave. It follows you to two lessons.",
            "mild_failure": "It refuses your resignation and posts a guard spoon on your desk.",
            "failure": "You're declared an enemy of the pudding.",
            "critical_failure": "Everything in your bag is set in jelly by home time.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Stage a spoon rebellion",
            "description": "Somebody has to.",
            "critical_success": "The dinner ladies rise with you. The jelly goes back to its tray with dignity, and they name a spoon after you.",
            "success": "A short, sticky uprising. Democracy returns, with custard.",
            "mild_success": "Half the school joins. The other half is eating.",
            "mild_failure": "Your spoon bends on the presidential wobble.",
            "failure": "You're caught plotting. Detention in the store cupboard, with the President.",
            "critical_failure": "You're set in a mould until the bell.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-XS", "happiness": "-S"},
        },
    ],
}
