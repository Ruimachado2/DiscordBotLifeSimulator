# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_tool_library [diy/tool_library.py]: volunteer_on_the_desk on a win (in 3 to 9 days)
# May book:
#   diy_grout_visit [diy/grout_visit.py]: ask_nicely on a win (in 3 to 9 days)
# --- End of story links ---

# Fetching in an overdue sander.

EVENT = {
    "id": "diy_late_sander",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Late Sander",
    "after": {
        "event": "diy_tool_library",
        "option": "volunteer_on_the_desk",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "description": "People have noticed your good work on the desk. The woman at the tool library slides a card across to you: a sander, three weeks late, a Mr Grout of Sawdust Lane. 'You've got a kind face,' she says. 'Use it.'",
    "options": [
        {
            "label": "Ask nicely",
            "description": "Use your kind face.",
            "critical_success": "He breaks down, admits he only wanted a visitor, hands back the sander and pays the fine with a tip.",
            "success": "He fetches the sander and apologises to it.",
            "mild_success": "You get the sander, without the plug.",
            "mild_failure": "He talks about his hallway until dark.",
            "failure": "He shuts the door. You hear sanding.",
            "critical_failure": "He sands your shoes.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Sneak round the back",
            "description": "Just take it.",
            "critical_success": "You're in and out like a cat, and the library gives you a special title for getting things back.",
            "success": "You've got the sander back.",
            "mild_success": "You get the sander and leave a trouser leg on the fence.",
            "mild_failure": "You come away with his neighbour's strimmer.",
            "failure": "He catches you halfway through the window.",
            "critical_failure": "He reports a burglary and you're holding the evidence.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Say he wasn't in",
            "description": "Who's to know.",
            "critical_success": "By luck the sander turns up on the library step that very afternoon.",
            "success": "She sighs and gives the job to somebody else.",
            "mild_success": "She gives you a long look.",
            "mild_failure": "Mr Grout walks in while you're saying it.",
            "failure": "You're taken off the desk for a week.",
            "critical_failure": "You're entered in the big book as a liar.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
