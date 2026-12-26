# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   invent_whiskerton_memoirs [inventions/whiskerton_memoirs.py]: listen_to_his_gossip on a win (in 5 to 14 days)
# --- End of story links ---

# The Cat Translator

EVENT = {
    "id": "invent_cat_translator",
    "title": "The Cat Translator",
    "description": (
        "You've built a collar that translates cat noises into English. "
        "You test it on Mrs Pemberton's cat, Lord Whiskerton, who lives "
        "three doors down.\n\n"
        "The collar crackles into life. 'At last,' says Lord Whiskerton, "
        "in a deep, posh voice. 'I have a great deal to say about this street.'"
    ),
    "options": [
        {
            "label": "Listen to his gossip",
            "description": "Cats see everything.",
            "critical_success": "Lord Whiskerton tells you where the town's lost treasure is buried. It's real. You dig it up behind the bowls club.",
            "success": "You learn every secret on the street, including who's been stealing the milk. You feel very powerful.",
            "mild_success": "Most of the gossip is about birds, but a little bit is about your neighbour's new hairdo.",
            "mild_failure": "He only wants to talk about how much he hates you. He has a list.",
            "failure": "He tells everyone on the street what you do when you think nobody's watching. Cats are always watching.",
            "critical_failure": "He reveals the street's secrets so loudly that the neighbours all fall out. They blame you. They're right.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "critical_success_effects": {"money": 800},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Sell the translator",
            "description": "Every cat owner in the land will want one.",
            "critical_success": "The translator sells out worldwide. You're rich, though cats everywhere now complain about the food in fluent English.",
            "success": "You sell a hundred collars at the market. The cat owners are delighted, then mostly upset.",
            "mild_success": "You sell a few, but most cats just use them to demand dinner earlier.",
            "mild_failure": "Customers want refunds because their cats say rude things about them.",
            "failure": "A cat on the evening news uses your collar to accuse its owner of a crime. Your collar is banned.",
            "critical_failure": "Cats everywhere unite through your collars and go on strike. The whole country has mice. They blame you.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+L", "stress": "+S"},
        },
        {
            "label": "Ask him the meaning of life",
            "description": "Cats seem like they know.",
            "critical_success": "He tells you. It's beautiful, simple and involves a sunny windowsill. You've never felt calmer.",
            "success": "'Naps,' he says, 'and dignity.' It changes your whole outlook.",
            "mild_success": "He tells you, but in such a posh accent you only catch half of it.",
            "mild_failure": "He says it's 'tuna' and walks off.",
            "failure": "He tells you there is no meaning, then knocks your tea off the table to prove it.",
            "critical_failure": "He tells you the truth about the universe. You don't sleep for a week.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Switch it off and pretend it never happened",
            "description": "Some things should stay as meows.",
            "critical_success": "You switch it off and Lord Whiskerton purrs and curls up on your lap. Some things don't need words.",
            "success": "You switch it off. Lord Whiskerton gives you a long look, then leaves. It's for the best.",
            "mild_success": "You switch it off, though he keeps miaowing in a way that sounds a lot like 'coward'.",
            "mild_failure": "It won't switch off. He narrates your whole evening, unkindly.",
            "failure": "He takes the collar to Mrs Pemberton. She now knows everything you said about her hedge.",
            "critical_failure": "He keeps the collar and becomes a local celebrity. He gives interviews about you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
    ],
}
