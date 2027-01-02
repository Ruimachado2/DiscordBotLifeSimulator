# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_clipboard_duty [waiting_rooms/clipboard_duty.py]: settle_it_with_a_ruling on a win (in 4 to 10 days)
# --- End of story links ---

# A Question of Hedge

EVENT = {
    "id": "wait_hedge_ruling",
    "faction": "neighbours",
    "stages": ["senior"],
    "once": True,
    "title": "A Question of Hedge",
    "after": {
        "event": "wait_clipboard_duty",
        "option": "settle_it_with_a_ruling",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "description": "People have heard how you settled things in the doctor's queue. Two neighbours are at your door with a length of string, a photograph from 1979 and a hedge to argue about.",
    "options": [
        {
            "label": "Measure it properly",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_frog_return_visit",
                                "option": "run_them_a_bath_to_sit_in",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A frog you know holds the far end of the string. Six inches one way, and both accept it.",
                    "failure": "The frog holding the far end of your string hops off, and so does the peace.",
                }
            ],
            "description": "Get down on your knees.",
            "critical_success": "The hedge turns out to be yours to name. Both sides shake hands and pay you a fee in biscuits and cash.",
            "success": "Six inches one way. Both accept it, because you used string.",
            "mild_success": "They accept the measurement but not the photograph.",
            "mild_failure": "Your knees get stuck down there and they argue over your head.",
            "failure": "The string snaps and the peace is over.",
            "critical_failure": "You discover the hedge is on your land, and now they both want you to cut it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Rule that the hedge belongs to itself",
            "description": "Very old wisdom.",
            "critical_success": "They are so struck by this that they trim it together every Saturday from now on.",
            "success": "A thoughtful silence. They go home to consider it.",
            "mild_success": "One likes it. The other says it's the sort of thing you would say.",
            "mild_failure": "They ask what that means and you don't know.",
            "failure": "Both now think the hedge is theirs and you're against them.",
            "critical_failure": "The hedge is reported to the council for living there without permission.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Say you only do queues",
            "description": "Stick to what you know.",
            "critical_success": "They're so impressed by your modesty that they bring you a cake anyway.",
            "success": "They quite understand and go to bother the vicar.",
            "mild_success": "They go, leaving the photograph.",
            "mild_failure": "They offer to queue for your ruling.",
            "failure": "They form a queue on your step. You can't argue with that.",
            "critical_failure": "They decide you've taken a side and won't say which.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
