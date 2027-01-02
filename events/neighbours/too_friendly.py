# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_barnaby_parents_evening [neighbours/barnaby_parents_evening.py]: confront_him_directly, investigate_at_night on a win (in 5 to 14 days)
# --- End of story links ---

# The Very Nice Neighbour

EVENT = {
    "id": "neighbour_too_friendly",
    "once": True,
    "title": "The Very Nice Neighbour",
    "description": (
        "A new neighbour called Barnaby moves in next door. He brings you a "
        "casserole every single day, knows your birthday, and waves at you "
        "from the window at all hours.\n\n"
        "He is unusually tall, wears a long trench coat in all weather, and "
        "you are increasingly sure he is three children standing on each "
        "other's shoulders."
    ),
    "options": [
        {
            "label": "Confront him directly",
            "description": '"Barnaby. How many of you are there?"',
            "critical_success": "The coat sighs and three children climb out to shake your hand one by one. They promise casseroles for life, and a fourth one appears to sign the deal.",
            "success": 'There is a long pause. Then the coat whispers "three". You agree to keep their secret in exchange for unlimited casseroles.',
            "mild_success": "The coat whispers 'two and a half', which raises more questions than it answers. The casseroles continue, slightly smaller.",
            "mild_failure": "Barnaby laughs nervously and talks about the weather for twenty minutes. The casseroles keep coming, but now they're a bit burnt.",
            "failure": "Barnaby is just a very tall, very nice man. He is deeply hurt. The casseroles stop. You miss them terribly.",
            "critical_failure": "Barnaby is just very tall, and you made your accusation in front of the whole street. A petition has been started. It is about you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "health": "+M"},
        },
        {
            "label": "Out-nice him",
            "description": "Bake back. Wave harder.",
            "critical_success": "Your kindness war goes national. The street is voted the friendliest in Britain, and Barnaby presents you with a trophy made of casserole dishes.",
            "success": "You start a friendly war of kindness. Soon the whole street is swapping cakes and nice words. It's the nicest road in the country.",
            "mild_success": "The street warms up, but Barnaby keeps winning. Every cake you bake comes back as two cakes and a card. Lovely, if exhausting.",
            "mild_failure": "Your muffins arrive just as Barnaby hands you a quilt embroidered with your life story. You feel underprepared and slightly watched.",
            "failure": "Barnaby responds to your muffins with a hand-knitted jumper with your face on it. Then a portrait. Then a statue. You cannot keep up.",
            "critical_failure": "The niceness gets out of control. While you're at the shops, Barnaby turns your whole home into a museum about you. You still can't find the kettle.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
        },
        {
            "label": "Investigate at night",
            "description": "Binoculars. Notebook. Dark clothing.",
            "critical_success": "You film three children climbing out of the coat at 2 a.m. and back in at six. You keep the footage to yourself and sleep better than you have in years.",
            "success": "You catch Barnaby at 2 a.m. splitting into three children who immediately start a pillow fight. Mystery solved. You sleep like a baby.",
            "mild_success": "You spot three pairs of tiny trainers by Barnaby's door, then nod off in the hedge before you see any more. Case almost closed.",
            "mild_failure": "You stake out all night and see nothing but a fox. In the morning Barnaby waves and asks if you'd like a blanket for tonight.",
            "failure": "You fall into Barnaby's pond. Barnaby, all three of him, fishes you out, wraps you in a towel and gives you a casserole.",
            "critical_failure": "You climb the fence in the dark, set off every security light and get stuck in a trellis. Barnaby rescues you while the whole street watches.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "-M"},
        },
        {
            "label": "Just enjoy the casseroles",
            "description": "Free food is free food.",
            "critical_success": "You eat the best food of your life every single day. You glow, you sleep well, and a food writer asks if Barnaby takes orders.",
            "success": "You stop asking questions and eat like royalty. Your fridge has never been fuller and your heart never warmer.",
            "mild_success": "The casseroles are delicious, but it's always the same one. Day forty-two of lentil hotpot. You're healthy, if a little bored.",
            "mild_failure": "You eat so many casseroles you need bigger trousers. Barnaby notices and sends round a salad, which somehow feels worse.",
            "failure": "The casseroles keep coming. Eleven a day. You have run out of fridge, freezer and cupboard space. You are now storing them in the bath.",
            "critical_failure": "You eat a casserole that turns out to have been meant for Barnaby's prize pig. It does not agree with you. Barnaby sends a get-well casserole.",
            "checks": {"stress": -1},
            "effects": {"health": "+M", "happiness": "+M", "stress": "-S"},
        },
    ],
}
