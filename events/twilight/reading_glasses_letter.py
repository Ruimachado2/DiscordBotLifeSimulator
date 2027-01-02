# A Letter to the Paper

EVENT = {
    "id": "twilight_letter_to_the_paper",
    "stages": [
        "senior",
    ],
    "title": "A Letter to the Paper",
    "description": "The local paper has printed that nobody over sixty-five can parallel park, whistle properly or stay up past nine. You have found the good pen.",
    "options": [
        {
            "label": "Write an angry reply",
            "key": "write_a_stinging_reply",
            "description": "Underline things.",
            "critical_success": "Your letter fills the front page and strangers shake your hand in the street.",
            "success": "It's printed in full, and the editor apologises underneath.",
            "mild_success": "It's printed, cut down to a rather mild sentence.",
            "mild_failure": "They print it under the heading 'Another view from the elderly'.",
            "failure": "It isn't printed, though you buy the paper all week to check.",
            "critical_failure": "You post your shopping list instead, and they print that with a comment.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
                "money": "-XS",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Stay up past nine out of spite",
            "description": "With witnesses.",
            "critical_success": "You see the dawn, feel magnificent and send the editor a photograph of it.",
            "success": "You last until midnight and announce it to anyone who'll listen.",
            "mild_success": "You make half past ten, which counts.",
            "mild_failure": "You nod off at five to nine with the pen in your hand.",
            "failure": "You stay up, feel dreadful for two days and prove nothing.",
            "critical_failure": "You doze off with cocoa in your lap and wake stuck to the chair.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "checks": {
                "health": 1,
            },
        },
        {
            "label": "Organise a mass whistle",
            "description": "Outside the newspaper office.",
            "critical_success": "Forty pensioners whistle in harmony and the paper devotes a whole page to your triumph.",
            "success": "The editor comes out, surrenders and gives everyone a biscuit.",
            "mild_success": "Six of you whistle, somewhat unevenly.",
            "mild_failure": "It rains, and wet whistling is very hard.",
            "failure": "Every dog in the street arrives, their owners are cross and the point is lost.",
            "critical_failure": "The whistling summons the council, who take names.",
            "effects": {
                "social": "+L",
                "stress": "+XS",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "failure": {
                    "neighbours": "-1",
                },
                "critical_failure": {
                    "council": "-1",
                },
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Line the bin with it",
            "description": "Don't let it bother you.",
            "critical_success": "You feel wonderfully calm, and find a money-off voucher on the back page.",
            "success": "The paper makes an excellent bin liner. Justice is done.",
            "mild_success": "You bin it, though you fish it out once to read it again.",
            "mild_failure": "The page you lined the bin with stares up at you all day.",
            "failure": "It goes on bothering you until bedtime, which is nine.",
            "critical_failure": "The bin bag splits and the article is all over the path.",
            "effects": {
                "stress": "-M",
            },
            "difficulty": "easy",
            "money_gained": {
                "critical_success": "+XS",
            },
        },
    ],
}
