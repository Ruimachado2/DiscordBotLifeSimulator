# The Newspaper From Next Week

EVENT = {
    "id": "time_stale_newspaper",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Newspaper From Next Week",
    "description": (
        "A newspaper lands on your doormat dated next Thursday. Most of it "
        "is dull. The main story is a local pigeon who 'might be a bit "
        "famous'. The crossword is already filled in, in your handwriting.\n\n"
        "It's slightly damp, which feels like a warning."
    ),
    "options": [
        {
            "label": "Read the whole thing",
            "description": "Every page, including the adverts.",
            "critical_success": "You spot a small ad for a cheap bargain and a lucky horoscope, use both and have an amazingly good week. The paper crumbles when you finish.",
            "success": "You learn the bus is cancelled on Tuesday and a shop sale is on. A very small, very smug week follows.",
            "mild_success": "Most of it is dull, but you find a decent coupon and a recipe you wish to try.",
            "mild_failure": "You spend two hours reading about a parish council meeting that has not happened yet. You'd rather have those hours back.",
            "failure": "You find a short article about your own mistakes next week and then make them anyway, out of sheer curiosity.",
            "critical_failure": "You read your own horoscope, which says you will fail, and spend the whole week quietly fulfilling it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["time_traveller"]},
                    "success": "You've met next week before. You skim straight to the bus times and the shop sale. A very small, very smug week follows.",
                    "failure": "Under 'Local News': 'Microwave user at it again.' You make the mistakes anyway, right on time.",
                }
            ],
        },
        {
            "label": "Finish the crossword",
            "description": "It's half done in your handwriting.",
            "critical_success": "The last clues are all about you. You finish perfectly and the paper politely turns itself into a small trophy.",
            "success": "You fill it in and feel a strange pride in your future self's work. It's a lovely hour.",
            "mild_success": "You complete most of it and stare for some time at a clue you will clearly never solve.",
            "mild_failure": "Your handwriting from next week is awful. You can't read the answers and give up, feeling grumpy.",
            "failure": "You fill in a wrong answer and next week's you will have to live with it. You are annoyed at both of you.",
            "critical_failure": "The crossword is a trap. Every answer spells out a rude word about you, in your own writing.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Show it to a friend",
            "description": "Is it a joke? Is it a wonder?",
            "critical_success": "Your friend is so thrilled you both spend the whole night reading it aloud and laughing. It becomes your favourite memory of the year.",
            "success": "Your friend is stunned, then excited. You pass an evening making silly guesses about next week.",
            "mild_success": "Your friend thinks it's a prank and is slightly impressed with the printing.",
            "mild_failure": "Your friend thinks you are being weird and asks if you have been sleeping properly.",
            "failure": "Your friend spots a headline about themselves, which you carefully hide, and now the pair of you have a tense afternoon.",
            "critical_failure": "Your friend reads about a party next week they weren't invited to. Both of you are sad, and the party is in the paper twice.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+S"},
        },
        {
            "label": "Use it to line the bin",
            "description": "It's only a paper.",
            "critical_success": "As it hits the bin the paper turns into a brand new bin liner, and a fiver falls out of the first page. Very neat.",
            "success": "The paper does its job as a bin liner. A clean bin is a sort of future, you decide.",
            "mild_success": "You bin it, and the bin smells faintly of next week. It's not as bad as you feared.",
            "mild_failure": "The paper tears and some of next week's news leaks across your kitchen floor.",
            "failure": "You miss the bin and the paper lands face up, so you read the headline anyway and feel foolish.",
            "critical_failure": "The bin eats the paper and disappears. A new bin has to be bought, and it will not say where the old one went.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "money_gained": {"critical_success": 5},
        },
    ],
}
