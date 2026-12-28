# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_forty_years_late [post_office/forty_years_late.py]: deliver_it_yourself on mild success or high success (in 3 to 9 days)
# --- End of story links ---

# Number Nine Knocks

EVENT = {
    "id": "post_number_nine_knocks",
    "after": {
        "event": "post_forty_years_late",
        "option": "deliver_it_yourself",
        "outcome": ["mild_success", "success"],
        "in_days": [3, 9],
    },
    "once": True,
    "title": "Number Nine Knocks",
    "description": "The woman from number 9 is on your step with the forty-year-old letter and two hats. 'You brought it,' she says, 'so you can help me answer it.'",
    "options": [
        {
            "label": "Help her write back",
            "conduct": "kind",
            "description": "Start with 'Dear'.",
            "critical_success": "The reply is so good that he's round by teatime, and they insist on you being witness to everything.",
            "success": "Two drafts and a pot of tea. She posts it humming.",
            "mild_success": "She keeps your first line and bins the rest.",
            "mild_failure": "It comes out sounding like a gas reminder.",
            "failure": "You spell his name wrong, in ink.",
            "critical_failure": "She posts your rough notes by mistake, including the bit about his ears.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Walk her to the clock",
            "description": "Some things can't be posted.",
            "critical_success": "He's there. He has been there quite often. You cry more than either of them.",
            "success": "A stroll, a bench, a shy old man and a very good afternoon.",
            "mild_success": "He's late. Ten minutes, on top of forty years.",
            "mild_failure": "It rains on both hats.",
            "failure": "She loses her nerve halfway and you walk home the long way.",
            "critical_failure": "You take her to the wrong clock and twist your ankle running to the right one.",
            "effects": {
                "happiness": "+L",
                "fitness": "+XS",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Tell her she needs no help",
            "description": "She's managed this long.",
            "critical_success": "'Quite right,' she says, strides off and sends you a cake from the honeymoon caravan.",
            "success": "She thinks it over, nods and leaves you one of the hats.",
            "mild_success": "She goes, muttering about people who start things.",
            "mild_failure": "She stays on the step, thinking, until dark.",
            "failure": "She takes it as a no from him, somehow.",
            "critical_failure": "She tells the street you meddled and ran.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
