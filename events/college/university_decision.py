# The University Decision

EVENT = {
    "id": "university",
    "stages": ["young_adult"],
    "title": "The University Decision",
    "description": (
        "You've finished high school. Your future is uncertain. "
        "It's time to decide what comes next."
    ),
    "options": [
        {
            "label": "Go to university",
            "description": "Invest in your education.",
            "critical_success": "Your first-choice university accepts you with a personal note from the head of department calling your essay 'a joy'.",
            "success": "You get accepted into your preferred university!",
            "mild_success": "You get in, but only to your second-choice course. Medieval cheese history turns out to be quite interesting.",
            "mild_failure": "You spend the summer on application forms and end up on three waiting lists. Maybe next year.",
            "failure": "You struggle with the admission process and feel uncertain.",
            "critical_failure": "You send every application with your shopping list attached instead of your personal statement. Nobody writes back.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "money": "-S", "stress": "+S"}
        },
        {
            "label": "Get a full-time job",
            "description": "Start earning money immediately.",
            "critical_success": "You land a great job, and your boss is so impressed that you get a desk by the window and a mug with your name on it.",
            "success": "You find a great job with opportunities for growth.",
            "mild_success": "You get the job, but your first month is spent fixing the printer. Still, the money is decent.",
            "mild_failure": "You find a job, though not one you'd have chosen. The hours are long and the pay is fine at best.",
            "failure": "You struggle to find a job you actually enjoy.",
            "critical_failure": "The only job you can find is standing outside a phone shop dressed as a giant phone. Your battery icon is always low.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "intelligence": "-XS"},
            "sets": {"income": 7},
            "failure_sets": {"income": 4}
        },
        {
            "label": "Travel for a year",
            "description": "Explore the world before settling down.",
            "critical_success": "You see six continents, learn three languages and make friends on every one of them. You come home glowing.",
            "success": "You meet incredible people and discover new perspectives.",
            "mild_success": "You have an amazing time, but lose your luggage in week one and travel the rest of the year in the same three T-shirts.",
            "mild_failure": "You get as far as the first country, love it, and run out of money there. You come home early, but tanned.",
            "failure": "You spend more money than expected and have to return early.",
            "critical_failure": "You spend most of your budget in the airport during a four-day delay. You never actually leave the country.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "money": "-M"},
            "sets": {"personality": {"curious": "+1"}}
        },
        {
            "label": "Take a year off",
            "description": "Figure out what you really want.",
            "critical_success": "You discover pottery, astronomy and sailing, in that order, and somehow all three come together in your future plans.",
            "success": "You discover a passion that changes your plans.",
            "mild_success": "You discover a passion, but it's competitive yo-yo. Your plans change, a little.",
            "mild_failure": "You try twelve hobbies in twelve months and stick with none of them. At least you can juggle now.",
            "failure": "You spend most of the year feeling directionless.",
            "critical_failure": "You spend the whole year on the sofa and leave it once, to answer the door to a parcel that wasn't yours.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS"}
        }
    ]
}
