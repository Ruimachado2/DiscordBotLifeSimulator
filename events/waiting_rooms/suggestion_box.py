# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_ticket_number [waiting_rooms/ticket_number.py]: wait_it_out on a loss (in 3 days)
# --- End of story links ---

# Have Your Say

EVENT = {
    "id": "wait_suggestion_box",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "wait_ticket_number",
        "option": "wait_it_out",
        "outcome": "loss",
        "in_days": 3,
    },
    "title": "Have Your Say",
    "description": "Still upset about your long wait at the council, you go back and notice a suggestion box next to the ticket machine. It has a small padlock and, by the look of the dust, hasn't been opened since it arrived.",
    "options": [
        {
            "label": "Suggest more chairs",
            "description": "A calm, sensible idea.",
            "critical_success": "Forty chairs arrive next morning with your name on a brass plate.",
            "success": "Someone actually reads it. Two new chairs appear.",
            "mild_success": "One chair appears, with a wobble.",
            "mild_failure": "They remove a chair to study the problem.",
            "failure": "Your handwriting is read as 'more hairs'.",
            "critical_failure": "They remove all the chairs while they study the idea, and ask you to lead the meetings about it, standing up.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "sets": {
                "rep": {
                    "council": "+1",
                }
            },
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Suggest abolishing tickets",
            "description": "Dream big.",
            "critical_success": "The town holds a festival and the ticket machine is retired with honours.",
            "success": "They trial it for a morning. It's glorious chaos and you're a hero.",
            "mild_success": "They keep the tickets but make them a nicer colour.",
            "mild_failure": "The ticket machine hears, and gives you number nine thousand.",
            "failure": "Without tickets everyone pushes and fights, and they say it's your fault.",
            "critical_failure": "The ticket machine won't give you a ticket ever again.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "difficulty": "hard",
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                }
            },
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Peek inside",
            "description": "What did other people suggest?",
            "critical_success": "Inside are decades of kind notes and an old envelope marked 'for whoever looks'. It has money in.",
            "success": "You read a lovely poem about the radiator and put it back.",
            "mild_success": "Just one note, saying 'don't look in here'.",
            "mild_failure": "The padlock snaps in your hand.",
            "failure": "You're caught with your arm in up to the elbow and charged for the padlock.",
            "critical_failure": "Your arm stays in the box. You go home wearing it.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"intelligence": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
