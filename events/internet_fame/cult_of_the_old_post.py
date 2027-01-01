# The Prophecy of the Soggy Sandwich
# The start of a short story chain. Rare, and happens only once.

EVENT = {
    "id": "net_post_cult",
    "weight": 0.5,
    "once": True,
    "title": "The Prophecy of the Soggy Sandwich",
    "description": (
        "Six years ago you posted on Chirpr: 'the sandwich knows what it "
        "did'. You don't remember why. Overnight, 40,000 strangers have "
        "decided it is a prophecy.\n\n"
        "They call themselves the Sandwichites. They've built a shrine out "
        "of bread rolls outside your house and keep asking what the "
        "sandwich did."
    ),
    "options": [
        {
            "label": "Accept the role of Prophet",
            "description": "Wear a robe. Speak in riddles.",
            "critical_success": "Your first sermon is so profound that the Sandwichites build you a throne of baguettes and a small chapel with a lovely deli counter.",
            "success": "You announce 'the crust is the beginning and the end'. They weep with joy and send you a lifetime supply of artisan sourdough.",
            "mild_success": "The Sandwichites accept you, but they want sermons twice a day. You run out of bread puns by Thursday and start recycling them.",
            "mild_failure": "Your first riddle is too confusing even for the Sandwichites. Half of them leave to follow someone who once posted about crisps.",
            "failure": "You trip over the bread shrine during your first sermon. A splinter faction declares the shrine itself the true prophet.",
            "critical_failure": "You announce the world will end at noon on Tuesday. Tuesday comes. Nothing happens. The Sandwichites forgive you, but they want refunds.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M", "money": "+XS", "stress": "+S"},
            "choice_sets": {"flags": ["cult_following"]},
        },
        {
            "label": "Explain it meant nothing",
            "description": "It was a typo. Probably.",
            "critical_success": "The Sandwichites take it with such grace that they turn the shrine into a free community sandwich bar. You cut the ribbon at the opening.",
            "success": "They accept it gracefully and disband. One of them leaves you a nice thank-you sandwich.",
            "mild_success": "Most of them disband, but a few still turn up on Sundays. They're quite nice, and they bring sandwiches.",
            "mild_failure": "They accept it meant nothing, then decide 'nothing' is the prophecy. They're now the Nothingites, and they still camp on your lawn.",
            "failure": "'Meant nothing' is decoded as an anagram. The cult doubles in size and now has a choir.",
            "critical_failure": "Your explanation is decoded as three anagrams, a date and a sandwich recipe. The cult triples. They make the recipe. It's terrible.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
            # Only a clean success sends them home for good.
            "mild_success_sets": {"flags": ["cult_following"]},
            "failure_sets": {"flags": ["cult_following"]},
        },
        {
            "label": "Reveal what the sandwich did",
            "description": "Make something up. Make it good.",
            "critical_success": "Your tale of the treacherous tuna becomes a bestselling trilogy and a film. A sandwich chain names its flagship shop after you.",
            "success": "You spin an epic tale of a tuna sandwich that betrayed a king. It becomes a bestselling book. Chapter 12 is just mayonnaise.",
            "mild_success": "Your story becomes a modest pamphlet. It sells a few copies, mostly at the shrine, and everyone argues about chapter two.",
            "mild_failure": "You make up a story about a cheese sandwich that stole a bike. It's not your best work. The Sandwichites demand a sequel.",
            "failure": "You blurt out 'it was rude to a pigeon'. A pigeon rights group and the Sandwichites go to war on your lawn.",
            "critical_failure": "You claim the sandwich insulted a duke. An actual duke hears about it and sues. The Sandwichites rally behind you, which makes it much worse.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "intelligence": "+S", "happiness": "+M"},
            "choice_sets": {"flags": ["cult_following"]},
        },
        {
            "label": "Eat the shrine",
            "description": "It's bread. You're hungry.",
            "critical_success": "You eat the whole shrine in one sitting. The Sandwichites proclaim a miracle, rebuild it from fresh bread and invite you back every Sunday.",
            "success": "The Sandwichites see this as the ultimate holy act. You are fed, worshipped, and full.",
            "mild_success": "You eat half the shrine, then get full. The Sandwichites display the rest in a glass case as 'holy leftovers'.",
            "mild_failure": "Some of the rolls are a bit stale. You spend the afternoon chewing very, very slowly in front of a silent, horrified crowd.",
            "failure": "Some of those rolls were three weeks old. You spend the weekend regretting your theology.",
            "critical_failure": "The shrine was held together with wallpaper paste, and you eat the lot. It sets. So, for ever, do you. The Sandwichites build a second shrine round you.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "happiness": "+M", "stress": "-S"},
            "choice_sets": {"flags": ["cult_following"]},
            "deadly": "Ate a shrine held together with wallpaper paste",
        },
    ],
}
