# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_uncle_timeshare [family_chaos/uncle_timeshare.py]: question_brad_about_the_small_print on a win (in 6 to 14 days)
# --- End of story links ---

# Follows questioning Brad at the timeshare meeting (family_uncle_timeshare).

EVENT = {
    "id": "family_gordon_thought_about_it",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Gordon Has Thought About It",
    "description": "Your questions made Uncle Gordon 'think about it', for the first time in his life. He enjoyed it enormously. He has been thinking ever since, and has now thought his way into one seventh of a beach hut. He gets it on Tuesdays. He wants you to see it.",
    "after": {
        "event": "family_uncle_timeshare",
        "option": "question_brad_about_the_small_print",
        "outcome": "win",
        "in_days": [6, 14],
    },
    "options": [
        {
            "label": "Admire the beach hut",
            "description": "It's Tuesday. There's no getting out of it.",
            "critical_success": "It's a lovely hut with a kettle and a view. Gordon gives you his Tuesdays in the school holidays, for keeps.",
            "success": "You sit with Gordon on two deckchairs and watch the sea. He says it's the best thing he never read the small print on.",
            "mild_success": "The hut is very small. So is the tea. It's nice.",
            "mild_failure": "You arrive during someone else's seventh.",
            "failure": "The door is stuck and the tide is coming in. Gordon says Wednesday's people will sort it.",
            "critical_failure": "It is not a beach hut. It is a photograph of one, and Gordon owns a seventh of the frame.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "checks": {"happiness": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Read the small print for him",
            "description": "You've had practice.",
            "critical_success": "You find that Gordon also owns a seventh of the car park, which is worth an enormous fortune. He sells it and splits the money with you.",
            "success": "It's a good deal, for once. Gordon glows. You've made a careful man of him, he says, and buys lunch.",
            "mild_success": "It's fine, but it has to be painted every year.",
            "mild_failure": "The print is very small and it is windy. It's now at sea.",
            "failure": "Rule nine says you must pay if Gordon can't. You did not know you were in rule nine.",
            "critical_failure": "The man who sold it is called Brad. A different Brad. He has the same pen.",
            "critical_success_effects": {"money": 3500},
            "effects": {"intelligence": "+S", "money": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you're busy on Tuesdays",
            "description": "All of them, from now on.",
            "critical_success": "Gordon takes a neighbour instead. They get married in the hut in June. You get cake and no sand.",
            "success": "He understands, and sends a postcard from the hut every week.",
            "mild_success": "He offers to swap to another Tuesday. There are no other Tuesdays.",
            "mild_failure": "He sits in the hut alone and rings you to describe the sea.",
            "failure": "He brings the deckchairs to your front room so you don't miss out.",
            "critical_failure": "He sells you his seventh, as a surprise, by leaving the key under your mat with a long list of jobs.",
            "effects": {"stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"social": "-S"},
        },
    ],
}
