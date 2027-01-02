# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   friend_shed_society_summons [friends/shed_society_summons.py]: take_the_oath on a win (in 12 days)
# --- End of story links ---

# The Secret Society of the Shed

EVENT = {
    "id": "friend_shed_society",
    "stages": ["teen"],
    "title": "The Secret Society of the Shed",
    "description": (
        "Your friends have formed a secret society in someone's dad's "
        "shed. It has robes made of bin bags, a password ('lawnmower') "
        "and a sacred object, which is a slightly mouldy garden gnome.\n\n"
        "They want you to join. First, you must pass the initiation."
    ),
    "options": [
        {
            "label": "Take the oath",
            "description": "Swear loyalty to the gnome.",
            "critical_success": "The gnome blinks. Nobody can prove it, but you're made Grand High Gardener on the spot.",
            "success": "You swear the oath with real feeling. You get a bin-bag robe and a secret handshake that takes eleven minutes. 'We will call upon you,' says the gnome. It does not say when.",
            "mild_success": "You're in, but only as a learner. Your job is guarding the door from the cat.",
            "mild_failure": "You giggle during the oath. The society lets you join for a trial period, with a smaller bin bag.",
            "failure": "You call the gnome 'Gary' by mistake. The gnome's name is clearly Lord Thistlewick. You're banished.",
            "critical_failure": "You knock the sacred gnome off its shelf. It smashes, the society starts fighting itself, and they all blame you.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "followup": {"event": "friend_shed_society_summons", "in_days": 12},
            "critical_failure_effects": {"social": -30, "stress": 20},
        },
        {
            "label": "Start a rival society",
            "description": "The garage is bigger anyway.",
            "critical_success": "Your Order of the Garage has a disco ball, snacks and a mini fridge. Half the shed society defects within the week.",
            "success": "Your rival society does very well. The two groups hold a tense but thrilling meeting over a shared packet of biscuits.",
            "mild_success": "Your society has two members: you and your little cousin. You're the leader, at least.",
            "mild_failure": "Nobody joins your society. You hold meetings alone and take very detailed minutes.",
            "failure": "The shed society declares war. Your bike is found completely wrapped in garden string.",
            "critical_failure": "Both societies join together against you. They put you on trial while you're not there and sentence you to look after the gnome for ever.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Tell the shed's owner",
            "description": "Somebody's dad deserves to know.",
            "critical_success": "The dad was the society's founder in 1989. He gives you his original robe and a knowing nod.",
            "success": "The dad laughs, brings everyone squash and asks if he can join. The society now has snacks and a grown-up.",
            "mild_success": "The dad doesn't mind but makes everyone clear the shed out. You find a lost cricket bat and feel useful.",
            "mild_failure": "The dad shuts it down, and everyone knows you told. Your mates are polite, but a bit cold.",
            "failure": "The society is closed down and the gnome is put in the bin. The whole group calls you 'the Grass' (the one who tells) for a term.",
            "critical_failure": "The dad turns the shed into a home gym. Nobody forgives you, and now there's a sweaty dad in there every evening.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Decline politely",
            "description": "You have homework. And self-respect.",
            "critical_success": "Your refusal is so mysterious that the society names you a Secret Honorary Member and leaves offerings on your doorstep.",
            "success": "They respect your choice. You get a quiet evening, and the society still waves at you in a secretive way.",
            "mild_success": "You get your homework done. They talk about you in the shed, but kindly.",
            "mild_failure": "Your friends spend every evening in the shed now. You get a lot of homework done, alone.",
            "failure": "Without you, they come up with an even better password. You'll never know what it is.",
            "critical_failure": "The society becomes the coolest thing at school. You are the only one not in it, and they have jackets now.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
        },
    ],
}
