# The Prophecy of the Soggy Sandwich
# The start of a short story chain. Rare, and happens only once.

EVENT = {
    "id": "net_post_cult",
    "sets": {"flags": ["cult_following"]},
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
            "success": "You announce 'the crust is the beginning and the end'. They weep with joy and send you a lifetime supply of artisan sourdough.",
            "failure": "You trip over the bread shrine during your first sermon. A splinter faction declares the shrine itself the true prophet.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M", "money": "+XS", "stress": "+S"}
        },
        {
            "label": "Explain it meant nothing",
            "description": "It was a typo. Probably.",
            "success": "They accept it gracefully and disband. One of them leaves you a nice thank-you sandwich.",
            "failure": "'Meant nothing' is decoded as an anagram. The cult doubles in size and now has a choir.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+S"}
        },
        {
            "label": "Reveal what the sandwich did",
            "description": "Make something up. Make it good.",
            "success": "You spin an epic tale of a tuna sandwich that betrayed a king. It becomes a bestselling book. Chapter 12 is just mayonnaise.",
            "failure": "You blurt out 'it was rude to a pigeon'. A pigeon rights group and the Sandwichites go to war on your lawn.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "intelligence": "+S", "happiness": "+M"}
        },
        {
            "label": "Eat the shrine",
            "description": "It's bread. You're hungry.",
            "success": "The Sandwichites see this as the ultimate holy act. You are fed, worshipped, and full.",
            "failure": "Some of those rolls were three weeks old. You spend the weekend regretting your theology.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "happiness": "+M", "stress": "-S"}
        }
    ]
}
