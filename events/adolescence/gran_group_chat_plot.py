# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_gran_in_group_chat [adolescence/gran_in_group_chat.py]: leave_the_chat on extreme failure (next day)
# --- End of story links ---

# The plot (after rebel_gran_in_group_chat, "Leave the chat", natural 1): the
# chat turns against the character, with Gran as its admin.

EVENT = {
    "id": "rebel_gran_group_chat_plot",
    "stages": ["teen", "young_adult"],
    "title": "Operation Cold Shoulder",
    "description": (
        "A friend with a guilty conscience shows you their phone. Since you left, "
        "the group chat has been renamed 'Operation Cold Shoulder'. There is a "
        "rota, a colour-coded map of where you sit and forty voice notes.\n\n"
        "At the top, in capitals, is the admin: GRAN. She has spotted you reading. "
        "She sends one thumb. It is pointing down."
    ),
    "after": {
        "event": "rebel_gran_in_group_chat",
        "option": "leave_the_chat",
        "outcome": "critical_failure",
        "in_days": 1,
    },
    "options": [
        {
            "label": "Battle Gran",
            "description": "A thumb war. Kitchen table. Winner takes the chat.",
            "critical_success": "You pin her thumb in four seconds. Gran bows, hands you admin and tells everyone you are the finest opponent since 1974. The chat is yours.",
            "success": "A long, fierce bout, and you win. Gran calls off the plot and asks for a rematch on Sunday.",
            "mild_success": "You scrape a draw. Gran calls off most of the plot, but keeps the map.",
            "mild_failure": "Gran wins, narrowly. You are let back in on probation, and your name in the chat is now 'Loser'.",
            "failure": "Gran flattens your thumb without looking up from her tea. The plot carries on, with a new chapter about your defeat.",
            "critical_failure": "Gran wins so fast that someone films it twice to be sure it happened. The video reaches everyone you know by lunch.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-M", "happiness": -15},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Sneak back in as someone else",
            "conduct": "shifty",
            "description": "A fake account. Say you're somebody's cousin.",
            "critical_success": "Your fake cousin is so persuasive that the chat votes to forgive you and depose Gran. Gran admits it was a fair coup.",
            "success": "You steer the plot gently into a plan for a picnic. You are invited.",
            "mild_success": "You learn the plot in time to dodge the worst of it, then quietly slip out again.",
            "mild_failure": "Gran asks your fake cousin what your mum's maiden name is. You leave in a hurry.",
            "failure": "You reply from the wrong account. Everyone sees, and Gran screenshots it.",
            "critical_failure": "Gran knew from the first message. She has been feeding you false plans all week, and you turn up to a party that isn't there, in costume.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Surrender with a cake",
            "description": "Home-made. Lopsided. Sincere.",
            "critical_success": "Gran cries, the plot is deleted and she teaches you her secret icing. Your friends queue for a slice.",
            "success": "Gran accepts the cake and your return. Operation Cold Shoulder is renamed 'Cake Club'.",
            "mild_success": "Gran takes the cake and lets you back in, on the condition that you reply to every thumb.",
            "mild_failure": "Gran eats the cake, says it's a bit dry and leaves you waiting outside the chat for another week.",
            "failure": "Gran says the cake is shop-bought. It isn't. The plot gains a rota for reviewing your baking.",
            "critical_failure": "The cake collapses onto Gran's phone. This is now considered an act of war, and your friends take her side.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Start a rival chat",
            "description": "Better name. Fewer thumbs.",
            "critical_success": "Everyone defects within the hour. Gran asks, very politely, if she may join, and brings biscuits.",
            "success": "Half your friends come across. It's peaceful, and the memes are better.",
            "mild_success": "Two people join. One of them is very good company.",
            "mild_failure": "Your new chat has one other member, and it is your little brother.",
            "failure": "Gran joins your chat under a false name and takes that one over too.",
            "critical_failure": "Nobody joins. You spend the evening talking to yourself, and somehow Gran is made admin of that as well.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
    ],
}
