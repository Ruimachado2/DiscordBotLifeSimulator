# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_rebel_group_project [adolescence/after_rebel_group_project.py]: teach_them_your_methods on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_rebel_group_project, when "teach_them_your_methods" went well.

EVENT = {
    "id": "then_rebel_group_project",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_rebel_group_project",
        "option": "teach_them_your_methods",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The Apprentice Foreman",
    "description": "You **taught the volcano builder your methods**, and they have got the hang of being in charge. Now they've taken over the queue for the drinking fountain and would like your professional opinion.",
    "options": [
        {
            "label": "Inspect the queue",
            "description": "Walk up and down it with your hands behind your back.",
            "critical_success": "The queue is flawless. Your pupil bows, and the whole line applauds your eye for a gap.",
            "success": "You suggest one small change and it flows like water. You get to go first.",
            "mild_success": "It's a decent queue, though your pupil argues about your one suggestion.",
            "mild_failure": "You point out a fault and your pupil moves you to the back.",
            "failure": "The queue turns into a heap. Both of you claim it was the other's idea.",
            "critical_failure": "A teacher arrives and decides the person with their hands behind their back is in charge of the mop.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Teach the gentle bit",
            "description": "Explain that bossing people goes better with a please.",
            "critical_success": "Your pupil says 'please' so warmly that two people offer to carry their bag. A legend is born, politely.",
            "success": "The pleases catch on. Everyone is happier, including the person at the back.",
            "mild_success": "They manage a please, at the end of the order, very loudly.",
            "mild_failure": "They add 'please' but keep the whistle.",
            "failure": "Your pupil decides manners are for people with no results.",
            "critical_failure": "Your pupil asks you to say please first, for bossing them about.",
            "effects": {"happiness": "+S", "intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Declare them graduated",
            "description": "Shake hands and let them get on with it.",
            "critical_success": "They present you with a certificate drawn in felt tip: Head Foreman, Retired. You treasure it.",
            "success": "A firm handshake. You walk off into a peaceful lunchtime.",
            "mild_success": "They let you go, after one more question about clipboards.",
            "mild_failure": "They say a good leader never leaves, and follow you about.",
            "failure": "They take it as you giving up on them, and look very small.",
            "critical_failure": "They hand your name to three other groups on the way out.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
