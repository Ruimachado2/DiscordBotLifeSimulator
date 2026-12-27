# The Genuine Mermaid

EVENT = {
    "id": "mus_dubious_mermaid",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Genuine Mermaid",
    "description": "The museum's star exhibit is a Genuine Mermaid. From this angle it is plainly half a doll and half a kipper. A visitor asks your honest opinion.",
    "options": [
        {
            "label": "Tell the truth",
            "description": "That is a kipper.",
            "critical_success": "Your honesty is so bracing that the curator puts up a new sign reading PROBABLY A KIPPER. Visitors double.",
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
            "description": "Who are we to say?",
            "critical_success": "Your speech on wonder gets a round of applause and a free family ticket.",
            "success": "The visitor leaves enchanted. The mermaid seems pleased.",
            "mild_success": "The visitor is half convinced, which is the right amount for half a fish.",
            "mild_failure": "The visitor produces a magnifying glass.",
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
    ],
}
