# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_aqua_aerobics [swimming_baths/aqua_aerobics.py]: keep_up_with_brenda on a big win (in 4 to 14 days)
# May book:
#   gym_chads_aqua_day [gym_chads/gym_chads_aqua_day.py]: teach_it_exactly_her_way on a win (in 3 to 12 days), if its conditions hold
#   swim_brenda_returns [swimming_baths/brenda_returns.py]: teach_it_exactly_her_way on a win (in 3 to 9 days)
# --- End of story links ---

# The Noodle Passes On

EVENT = {
    "id": "swim_brendas_noodle",
    "stages": ["adult", "senior"],
    "once": True,
    "title": "Brenda Cannot Make Tuesday",
    "description": "Brenda has gone to have her hip looked at. A foam noodle has been left on your doorstep with a note: 'You kept up. Tuesday, half six. Nobody leaves.'",
    "followup_only": True,
    "after": {
        "event": "swim_aqua_aerobics",
        "option": "keep_up_with_brenda",
        "outcome": "big_win",
        "in_days": [4, 14],
    },
    "options": [
        {
            "label": "Teach it exactly her way",
            "description": "Sceptre held high.",
            "critical_success": "Not one person leaves. Brenda, listening from a deckchair, says even she couldn't have been meaner.",
            "success": "A full, stern, splashy hour. They ask if you can do Thursdays.",
            "mild_success": "They do most of it and grumble the whole way, which she says is correct.",
            "mild_failure": "You shout 'nobody leaves' and three leave.",
            "failure": "The class corrects your Jolly Frog, loudly and all at once.",
            "critical_failure": "They all turn against you. Everyone's gran throws floats at you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Turn it into a gentle float",
            "description": "Everybody needs a lie down.",
            "critical_success": "The class has never been so happy. Two of them fall asleep and one proposes a statue.",
            "success": "Twelve pensioners and you, bobbing in silence. Bliss.",
            "mild_success": "Lovely, though a few ask when the exercise starts.",
            "mild_failure": "Brenda rings to ask why nobody is out of breath.",
            "failure": "The gentle float drifts into the adult lane swim, and there's an argument.",
            "critical_failure": "You nod off and wake alone with the pool cover coming across.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave the noodle at reception",
            "description": "Some power is too great.",
            "critical_success": "The receptionist takes it up, finds out she was born for this and buys you a cake in thanks.",
            "success": "You hand it over and walk away lighter.",
            "mild_success": "The receptionist accepts it, with the face of someone accepting a goose.",
            "mild_failure": "The receptionist says it's got your name on, and she means it.",
            "failure": "Brenda finds it by the leaflets. There is a very long silence on the telephone.",
            "critical_failure": "The noodle is on your doorstep again in the morning, wet.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
