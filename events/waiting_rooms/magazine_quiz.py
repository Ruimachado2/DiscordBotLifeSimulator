# The Quiz on Page Nine

EVENT = {
    "id": "wait_magazine_quiz",
    "title": "The Quiz on Page Nine",
    "description": "The only magazine left is from some years ago, and its quiz, 'What Sort of Person Are You?', has already been filled in by a stranger in green ink.",
    "options": [
        {
            "label": "Do it again underneath",
            "description": "In your own pen.",
            "critical_success": "Your score is so perfect that you win the competition on the back, which never closed.",
            "success": "You're a 'Sunny Optimist' and it's oddly cheering.",
            "mild_success": "You're 'Mostly Bs', whatever that means.",
            "mild_failure": "The last page of answers has been torn out.",
            "failure": "You're a 'Gloomy Badger'.",
            "critical_failure": "The green ink's owner returns and is deeply offended.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Mark the stranger's answers",
            "description": "They're wrong.",
            "critical_success": "You work out who they are from their answers, and they're so amazed at how well you understand them that they buy you lunch.",
            "success": "You find their score adds up wrong and feel very clever.",
            "mild_success": "You disagree with question four.",
            "mild_failure": "You can't read their sevens.",
            "failure": "You tut aloud and the room looks round.",
            "critical_failure": "The stranger was sitting beside you all along.",
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Ask the room the questions",
            "description": "A group effort.",
            "critical_success": "The whole room joins in, friendships are formed and nobody minds the two-hour wait.",
            "success": "A jolly game that passes the time.",
            "mild_success": "Two people play.",
            "mild_failure": "One man answers every question with his symptoms.",
            "failure": "Somebody cries at question six.",
            "critical_failure": "Question eight starts a feud that ends with a thrown cushion.",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "social": "-S",
                "stress": 20,
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Read the recipes instead",
            "description": "Safer.",
            "critical_success": "You find an old voucher that the shop, amazingly, still honours.",
            "success": "A very good idea for a crumble.",
            "mild_success": "Half the recipe is missing.",
            "mild_failure": "Every recipe is for meat in jelly.",
            "failure": "You're called in mid-recipe and never find out how it ends.",
            "critical_failure": "You're caught tearing out a page by the receptionist.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
