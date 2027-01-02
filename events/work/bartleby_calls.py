# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_laid_off [work/laid_off.py]: befriend_the_goat on a loss (in 5 to 15 days); take_the_redundancy_money (in 5 to 15 days)
# --- End of story links ---

# Bartleby the goat (work_laid_off) gets in touch after taking your job.

EVENT = {
    "id": "work_bartleby_calls",
    "title": "Bartleby Is on the Phone",
    "description": "It's Bartleby. The goat. The one with the tiny tie who came for your job.\n\nOr rather, it's his assistant, holding the phone to him. Things at your old firm are not going well. He has eaten the quarterly report. All four quarters.",
    "stages": [
        "young_adult",
        "adult",
    ],
    "once": True,
    "after": [
        {
            "event": "work_laid_off",
            "option": "take_the_redundancy_money",
            "in_days": [
                5,
                15,
            ],
        },
        {
            "event": "work_laid_off",
            "option": "befriend_the_goat",
            "outcome": "loss",
            "in_days": [
                5,
                15,
            ],
        },
    ],
    "options": [
        {
            "label": "Offer to help, for a fee",
            "description": "Consultants charge by the hour.",
            "critical_success": "You rebuild all four quarters from memory and charge a lot for it. Bartleby signs the cheque with a hoof, and adds an extra zero.",
            "success": "A few days of consultancy and a very nice invoice.",
            "mild_success": "You're paid, but only for the quarters he hadn't fully swallowed.",
            "mild_failure": "He eats your invoice. You send another, which he also enjoys.",
            "failure": "The report is beyond saving and so is your fee.",
            "critical_failure": "He eats your laptop. The firm says that's a matter between you and the goat.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Go and see how he's doing",
            "description": "He sounded very sad. For a manager.",
            "critical_success": "You find him asleep on your old chair. You share a biscuit, he shares some advice, and it is surprisingly good advice.",
            "success": "A nice visit. It oddly helps to see that the job is hard for everybody.",
            "mild_success": "He's pleased to see you, and keeps your scarf.",
            "mild_failure": "He's in a meeting. He's in it for three hours.",
            "failure": "Reception won't let you in without a lanyard. The goat has yours.",
            "critical_failure_effects": {"health": -22},
            "critical_failure": "He headbutts you out of the building. His assistant says it means he's busy.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Hang up",
            "description": "He made this mess. Then ate it.",
            "critical_success": "You hang up with such style that you feel five years younger.",
            "success": "Click. Very satisfying.",
            "mild_success": "You hang up, then wonder all evening how he is.",
            "mild_failure": "He rings back. And back.",
            "failure": "You hang up on your mum by mistake instead.",
            "critical_failure": "You miss, drop the phone in the sink and can still hear bleating.",
            "effects": {
                "stress": "-M",
                "happiness": "+XS",
            },
        },
    ],
}
