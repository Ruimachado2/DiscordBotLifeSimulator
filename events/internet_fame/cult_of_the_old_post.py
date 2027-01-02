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
            "critical_success": "Your first speech is so deep and wise that the Sandwichites build you a throne of baguettes and a small chapel with a lovely deli counter.",
            "success": "You announce 'the crust is the beginning and the end'. They weep with joy and send you a lifetime supply of artisan sourdough.",
            "mild_success": "The Sandwichites accept you, but they want speeches twice a day. You run out of bread jokes by Thursday and start using old ones again.",
            "mild_failure": "Your first riddle is too confusing even for the Sandwichites. Half of them leave to follow someone who once posted about crisps.",
            "failure": "You trip over the bread shrine during your first speech. A small group breaks away and says the shrine itself is the true prophet.",
            "critical_failure": "You announce the world will end at noon on Tuesday. Tuesday comes. Nothing happens. The Sandwichites forgive you, but they want refunds.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M", "money": "+XS", "stress": "+S"},
            "choice_sets": {"flags": ["cult_following"]},
        },
        {
            "label": "Explain it meant nothing",
            "description": "It was a typo. Probably.",
            "critical_success": "The Sandwichites take it so kindly that they turn the shrine into a free community sandwich bar. You cut the ribbon at the opening.",
            "success": "They take it well and stop meeting. One of them leaves you a nice thank-you sandwich.",
            "mild_success": "Most of them stop, but a few still turn up on Sundays. They're quite nice, and they bring sandwiches.",
            "mild_failure": "They accept it meant nothing, then decide 'nothing' is the prophecy. They're now the Nothingites, and they still camp on your lawn.",
            "failure": "They find a secret code hidden in the words 'meant nothing'. The cult doubles in size and now has a choir.",
            "critical_failure": "They find three secret codes in your words, plus a date and a sandwich recipe. The cult triples. They make the recipe. It's terrible.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
            # Only a clean success sends them home for good.
            "mild_success_sets": {"flags": ["cult_following"]},
            "failure_sets": {"flags": ["cult_following"]},
        },
        {
            "label": "Reveal what the sandwich did",
            "description": "Make something up. Make it good.",
            "critical_success": "Your story of the traitor tuna sandwich becomes three bestselling books and a film. A sandwich company names its biggest shop after you.",
            "success": "You spin an epic tale of a tuna sandwich that betrayed a king. It becomes a bestselling book. Chapter 12 is just mayonnaise.",
            "mild_success": "Your story becomes a modest pamphlet. It sells a few copies, mostly at the shrine, and everyone argues about chapter two.",
            "mild_failure": "You make up a story about a cheese sandwich that stole a bike. It's not your best work. The Sandwichites demand a sequel.",
            "failure": "You suddenly say 'it was rude to a pigeon'. A pigeon rights group and the Sandwichites go to war on your lawn.",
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
            "failure": "Some of those rolls were three weeks old. You spend the weekend wishing you had never been a prophet.",
            "critical_failure": "The shrine was held together with wallpaper paste, and you eat the lot. It sets. So, for ever, do you. The Sandwichites build a second shrine round you.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "happiness": "+M", "stress": "-S"},
            "choice_sets": {"flags": ["cult_following"]},
            "deadly": "Ate a shrine held together with wallpaper paste",
        },
    ],
}
