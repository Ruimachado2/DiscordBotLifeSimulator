# The Hamster Hedge Fund

EVENT = {
    "id": "money_hamster_hedge_fund",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "The Hamster Hedge Fund",
    "description": (
        "A man at the pub swears his hamster, Sir Nibbles, can pick winning shares by "
        "running on a wheel covered in company names. Sir Nibbles has 'beaten the market "
        "three years running' and now manages a fund.\n\n"
        "The man is offering you a stake. Sir Nibbles is wearing a tiny tie."
    ),
    "options": [
        {
            "label": "Invest a bit",
            "description": "Trust the hamster.",
            "critical_success": "Sir Nibbles picks a tiny company that invents a cure for hiccups. Your stake is worth a fortune. You send him a carrot.",
            "success": "The hamster's picks soar. You make a lovely profit and frame a picture of Sir Nibbles above the fireplace.",
            "mild_success": "A small profit. Sir Nibbles was asleep for most of the week, but still.",
            "mild_failure": "Sir Nibbles stuffs all your money in his cheeks. You get most of it back, damp.",
            "failure": "Sir Nibbles runs off the wheel and into a company that sells ice to penguins. It goes under.",
            "money_lost": {"critical_failure": -170},
            "critical_failure": "The fund collapses. Sir Nibbles flees the country with the money in his cheeks. Nobody's seen him since.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "-S", "happiness": "+S"},
            "critical_success_effects": {"money": "+XL"},
            "failure_effects": {"stress": 15},
            "money_gained": {"mild_failure": "+XS", "mild_success": "+S", "success": "+L"},
        },
        {
            "label": "Laugh it off",
            "description": "It's a hamster. Have another drink.",
            "critical_success": "You laugh so hard the whole pub joins in. You win the pub quiz afterwards with your new friends.",
            "success": "You have a lovely evening and keep your money. Sir Nibbles nods at you with respect.",
            "mild_success": "You keep your money. The man calls you 'a coward'. The hamster says nothing.",
            "mild_failure": "Next week Sir Nibbles is on the news, rich. You feel a small, hamster-shaped regret.",
            "failure": "Sir Nibbles makes the man a millionaire. You hear about it every time you're in the pub.",
            "critical_failure": "Sir Nibbles buys the pub. He bans you for laughing at him.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Start a rival fund with a gerbil",
            "description": "Two can play at this game.",
            "critical_success": "Your gerbil, Lady Whiskers, outperforms Sir Nibbles by miles. The newspapers call it 'the Rodent Wars'. You're rich.",
            "success": "Lady Whiskers has a good eye for shares. Your fund makes a decent return and a lot of friends. Lady Whiskers stays on as your fund manager.",
            "mild_success": "Lady Whiskers picks a few winners and a few duds. You break about even, but she's very cute and she moves in.",
            "mild_failure": "Lady Whiskers only picks companies that make sunflower seeds. Diversification is a problem.",
            "failure": "Lady Whiskers bites the investors. All of them. You're sued for gerbil damages.",
            "critical_failure": "Lady Whiskers and Sir Nibbles merge their funds and cut you out. Rodents look after their own.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"money": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"pets": "+1"},
        },
    ],
}
