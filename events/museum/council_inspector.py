# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_mus_council_inspector [museum/after_mus_council_inspector.py]: stall_with_tea on a win (in 2 to 8 days)
# --- End of story links ---

# The Exhibit Audit

EVENT = {
    "id": "mus_council_inspector",
    "faction": "council",
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Checking the Labels",
    "description": "A man from the council is checking that every label in the museum is true. The museum manager has locked herself in the office and pushed you forward.",
    "options": [
        {
            "label": "Walk him through it",
            "description": "Sounding sure is most of history.",
            "critical_success": "He's so moved by your tour that he doubles the grant and asks to volunteer.",
            "success": "He ticks every box, including the one for the mermaid.",
            "mild_success": "He passes it, with a note about the sandal.",
            "mild_failure": "He measures the sandal.",
            "failure": "He takes away a third of the labels, and you with them.",
            "critical_failure": "He says there is no proof of anything about the Saxons, and your name is on the form.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "intelligence": "+S",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Delay him with tea",
            "key": "stall_with_tea",
            "description": "Nobody can check with their mouth full.",
            "critical_success": "Four cups and a big piece of ginger cake later, he signs without leaving his chair.",
            "success": "He only gets through one room before home time.",
            "mild_success": "He drinks the tea and carries on, slower.",
            "mild_failure": "He takes it black and you only have milk already in.",
            "failure": "You spill the pot over his clipboard.",
            "critical_failure": "You spill the pot over an eighteenth-century map. That's one label he won't have to check.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
        },
        {
            "label": "Change the labels quickly",
            "description": "Add 'allegedly', meaning 'so they say', to everything.",
            "critical_success": "'Allegedly' is exactly what he was after. He calls it the most honest museum in the county.",
            "success": "He finds nothing to argue with, allegedly.",
            "mild_success": "He spots a few you missed, but approves of the spirit.",
            "mild_failure": "The ink is still wet and it's all over his sleeve.",
            "failure": "You've labelled the fire exit ALLEGEDLY.",
            "critical_failure": "You've labelled the inspector. He notices at the town hall.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "difficulty": "hard",
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Hand him your night report",
            "description": "Times, noises, biscuits.",
            "conditions": {
                "happened": [
                    {"event": "mus_night_log", "option": "stick_to_the_facts", "outcome": "win"}
                ]
            },
            "critical_success": "He reads it twice, says it's the only honest document in the building and signs on the spot.",
            "success": "A museum that logs its squeaks can't be doing much wrong. He ticks every box.",
            "mild_success": "He approves it, apart from the biscuits, again.",
            "mild_failure": "He wants a report on every other night too.",
            "failure": "He asks to meet the squeak.",
            "critical_failure": "He reads page two aloud at the town hall.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
    ],
}
