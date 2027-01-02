# There Are Two of You
# Follow-up to The Time Machine Microwave.

EVENT = {
    "id": "time_paradox_twins",
    "sets": {"flags": ["paradox_twins"]},
    "conditions": {"flags": ["time_traveller"]},
    "weight": 2,
    "once": True,
    "title": "There Are Two of You",
    "description": (
        "You wake up to find someone in your kitchen eating your cereal. It "
        "is you. Specifically, it is you from three weeks in the future, "
        "who used the microwave again and forgot how to go back.\n\n"
        'Future-you keeps saying "don\'t eat the yoghurt" in a haunted '
        "voice but refuses to explain why."
    ),
    "options": [
        {
            "label": "Share your life 50/50",
            "description": "One gets up, one stays in bed.",
            "critical_success": "One of you does things, one of you naps, and you're both invited to everything. You've never been so rested or so popular.",
            "success": "The system works brilliantly. You've never been so well rested, and somehow you're twice as popular, because everyone keeps seeing you everywhere.",
            "mild_success": "It works, except you both keep eating dinner. There is never enough food in the house. Otherwise, it's bliss.",
            "mild_failure": "You split the week, but you both take Friday off. You spend it arguing over the sofa, then watching telly together awkwardly.",
            "failure": "You both turn up to the same party wearing the same outfit. Everyone thinks it's a magic trick. Then you both reach for the last sausage roll and start a fight with yourself.",
            "critical_failure": "You both claim to be the original. A neighbour is asked to decide, chooses wrong, and you end up living in the shed.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Ask about the yoghurt",
            "description": "You need to know.",
            "critical_success": "Future-you explains everything. You bin the yoghurt, the eggs and a suspicious cheese. You feel healthier than you have in years.",
            "success": "After much persuasion, future-you explains that the yoghurt is three months out of date. You bin it. A dark future of tummy aches is averted.",
            "mild_success": "Future-you warns you about the yoghurt but forgets to mention the milk. You bin one, drink the other, and spend a queasy afternoon.",
            "mild_failure": "Future-you won't say, so you just sniff the yoghurt. The smell alone gives you a headache that lasts until teatime.",
            "failure": "Future-you is so secretive about it that you eat the yoghurt to find out why. This was the very thing future-you was trying to stop. You both get a stomach ache, and you feel it twice.",
            "critical_failure": "You eat the yoghurt. Future-you eats one too, to be supportive. You spend three days in bed, both of you, feeling it four times.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+L", "intelligence": "+S"},
        },
        {
            "label": "Send future-you back",
            "description": "Back into the microwave you go.",
            "critical_success": "Future-you vanishes perfectly and posts back three weeks of useful hints. The yoghurt warning is in capitals.",
            "success": "You set the timer to three weeks and future-you vanishes in a cloud of curry steam. They leave a thank-you note dated next month.",
            "mild_success": "Future-you goes back, but only two weeks forward. You'll have to meet again soon, awkwardly. Still, peace for now.",
            "mild_failure": "You set the timer wrong and send future-you to last Tuesday. Now they're always a day ahead and keep spoiling the telly.",
            "failure": "You set the timer wrong and send future-you back to 1987. Moments later, an old photo in your family album changes to show someone who looks a lot like you wearing a mullet.",
            "critical_failure": "You set the timer to DEFROST. Future-you comes out an hour later, slightly steaming, wearing a Victorian bonnet, and refuses to discuss it.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
        },
        {
            "label": "Start a magic act",
            "description": '"The Amazing Teleporting Twin".',
            "critical_success": "The Amazing Teleporting Twin sells out the pier for a month. A TV producer offers you a series, and you split a very large cheque with yourself.",
            "success": "You both perform on the pier, vanishing from one side of the stage and appearing at the other. Audiences go wild. The money is excellent, and you split it 50/50 with yourself.",
            "mild_success": "The act goes down well, but you're paid half in cash and half in sticks of rock. Split 50/50, obviously.",
            "mild_failure": "The trick works, but you both take the bow at the same time. The audience claps politely and asks for refunds on the way out.",
            "failure": "On opening night you both forget whose turn it is to disappear. You stand on stage staring at each other for ten minutes while a child in the front row explains the trick to everyone.",
            "critical_failure": "On opening night you both appear at once, and neither of you can disappear. A real magician in the audience calls you frauds. A small child agrees.",
            "checks": {"social": 1, "happiness": 1},
            "critical_success_effects": {"money": 1000},
            "effects": {"money": "+S", "social": "+M"},
        },
    ],
}
