# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mus_mermaid_petition [museum/mermaid_petition.py]: tell_the_truth on a big win (in 3 to 8 days)
# --- End of story links ---

# The Genuine Mermaid

EVENT = {
    "id": "mus_dubious_mermaid",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Real Mermaid",
    "description": "The museum's most famous item is a Real Mermaid. From here it is clearly half a doll and half a dried fish. A visitor asks what you honestly think.",
    "options": [
        {
            "label": "Tell the truth",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_mermaid_petition",
                                "option": "stand_by_the_kipper",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The visitor has heard about your kipper speech and agrees before you've finished. The curator sighs.",
                    "failure": "One of your old petitioners is passing, and the curator hears the row. You're banned from the whole fish wing.",
                },
            ],
            "description": "That is a smoked fish.",
            "critical_success": "Your honesty is so refreshing that the museum manager puts up a new sign saying PROBABLY A FISH. Twice as many visitors come.",
            "success": "The visitor thanks you and the curator, after a pause, agrees.",
            "mild_success": "The visitor believes you. The curator does not speak to you till teatime.",
            "mild_failure": "The visitor cries. They'd come a long way.",
            "failure": "The curator hears, and you're banned from the whole fish wing.",
            "critical_failure": "The mermaid's head turns, slowly, to look at you. You apologise to a kipper.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
        },
        {
            "label": "Defend the mermaid",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_mermaid_petition",
                                "option": "sign_the_petition_yourself",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You signed for her, and you meant it. The visitor leaves enchanted.",
                    "failure": "You're waving your petition signature about when the doll half falls off.",
                },
            ],
            "description": "Who are we to say?",
            "critical_success": "Your speech on wonder gets a round of applause and a free family ticket.",
            "success": "The visitor leaves enchanted. The mermaid seems pleased.",
            "mild_success": "The visitor is half convinced, which is the right amount for half a fish.",
            "mild_failure": "The visitor gets out a magnifying glass.",
            "failure": "The doll half falls off mid-speech.",
            "critical_failure": "The kipper half falls off into your hands. You reek for days.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_sets": {
                "flags": [
                    "mood_smells_of_fish",
                ],
            },
        },
        {
            "label": "Say you're just passing",
            "description": "No opinions on fish.",
            "critical_success": "The visitor respects your discretion and buys you a tea.",
            "success": "You slide away without comment.",
            "mild_success": "You slide away, but the visitor follows to the next room still asking.",
            "mild_failure": "You are wearing a volunteer badge you forgot about.",
            "failure": "You back into the case and set off the bell.",
            "critical_failure": "You flee through the wrong door into a committee meeting about the mermaid.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Give a short lecture on it",
            "description": "You did not get a degree for nothing.",
            "conditions": {"experiences": ["degree"]},
            "critical_success": "Your lecture on the history of fake mermaids is so good the museum pays you to do it weekly.",
            "success": "Kipper and doll are both explained, and both somehow more wonderful for it.",
            "mild_success": "The visitor keeps listening until you get to the second small note at the bottom.",
            "mild_failure": "Your degree wasn't in this, and it shows.",
            "failure": "The visitor has a better degree, in fish.",
            "critical_failure": "You talk until the lights go off. The mermaid is the only one left.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+XS"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
