# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_boules_missing_jack [sports_and_competitions/boules_missing_jack.py]: propose_a_replacement_jack on high success (in 6 to 18 days)
# --- End of story links ---

EVENT = {
    "id": "sport_boules_onion",
    "title": "The Onion Has a Cabinet",
    "description": "The boules club has written. The pickled onion you put forward as a jack has not been eaten. It has been mounted on velvet in a glass cabinet, and there is to be a ceremony.\n\n'It is not getting any younger,' says the letter. It is underlined twice.",
    "stages": ["adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "sport_boules_missing_jack",
        "option": "propose_a_replacement_jack",
        "outcome": "success",
        "in_days": [6, 18],
    },
    "options": [
        {
            "label": "Unveil it with a short speech",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
            "critical_failure": "The cabinet door sticks, you pull, and the onion is last seen heading for the pond.",
            "failure": "Your speech is about onions in general. It goes on.",
            "mild_failure": "You pull the cloth off and the cabinet comes with it. The onion survives.",
            "mild_success": "A short speech, a small clap and a very strong smell.",
            "success": "You say it rolled true and served with honour. Two members need handkerchiefs.",
            "critical_success": "The club votes you Keeper of the Onion for life, which comes with a sash and no duties.",
        },
        {
            "label": "Suggest it has earned one last end",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "A duck has been waiting for this. So have its friends.",
            "failure": "It disintegrates on the first throw. A minute's silence follows, with vinegar.",
            "mild_failure": "It rolls in a small circle and stops by the tea things.",
            "mild_success": "It plays one gentle end and goes back on its velvet.",
            "success": "It plays like it never left. Nobody can get near it.",
            "critical_success": "Every boule on the green finishes touching it. The club has never seen such a thing.",
        },
        {
            "label": "Eat it when nobody is looking",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-S", "social": "-M"},
            "critical_failure": "You are caught mid-crunch by the whole committee. Your photograph replaces the onion's.",
            "failure": "It has been in that cabinet too long. You know this now.",
            "mild_failure": "You drop the lid. Everyone turns round.",
            "mild_success": "Not bad. You leave a small radish in its place and hope.",
            "success": "Crisp, sharp and completely undetected.",
            "critical_success": "Delicious. The club decides it has ascended, and feels honoured.",
        },
        {
            "label": "Stay at home",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "The local paper prints 'ONION FOUNDER SNUBS ONION'.",
            "failure": "The club takes it to heart and sends you the minutes, all nine pages.",
            "mild_failure": "They send a photograph of your empty chair next to the onion.",
            "mild_success": "A quiet evening. They say the ceremony went fine without you.",
            "success": "A peaceful night in, with no onions at all.",
            "critical_success": "They assume you were too moved to come, and think the more of you.",
        },
    ],
}
