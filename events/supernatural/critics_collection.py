# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ghost_possessed_wardrobe [supernatural/ghost_possessed_wardrobe.py]: let_the_ghost_pick_your_outfit (in 6 to 12 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "ghost_critics_collection",
    "after": {
        "event": "ghost_possessed_wardrobe",
        "option": "let_the_ghost_pick_your_outfit",
        "outcome": "any",
        "in_days": [6, 12],
    },
    "title": "The Autumn Collection",
    "description": "The wardrobe's been humming for days. This morning the door opened by itself, just a crack. 'Darling,' said the voice from inside, 'you **let** me, that time. Nobody ever lets me. I've been working.' Something in there's rustling. 'There's to be a show. The church hall, tonight. There's only one model.'",
    "options": [
        {
            "label": "Walk for the ghost",
            "description": "Shoulders back. Think of nothing.",
            "conduct": "kind",
            "critical_success": "You come down the aisle of the church hall in a gown made of curtain, moonlight and somebody's good tablecloth. Nobody breathes. From the back, a voice that's been dead since 1963 says, 'Oh, darling. Yes.'",
            "success": "You wear eleven outfits, and only fall off one of them. They're on their feet. You can hear a wardrobe sobbing from here.",
            "mild_success": "There are nine people and a dog, but the dog knows what it's looking at.",
            "mild_failure": "People like the hats. The cape falls down a drain.",
            "failure": "The zip's from 1911. So's the pin. You bleed gently down the whole of the finale.",
            "critical_failure": "You're sewn into it. You turn, and the hall turns with you: the curtains, the bunting and the vicar. It's described as 'complete'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Suggest a few changes",
            "description": "Trousers, for example.",
            "conduct": "honest",
            "critical_success": "There's a terrible silence. Then the sound of scissors. The trousers are the best thing in the show, and the ghost tells everybody they were its idea.",
            "success": "It listens. It sulks, and it listens. You design a collar together.",
            "mild_success": "It agrees to one pocket. It calls it 'your pocket', in a very pointed voice.",
            "mild_failure": "'Trousers,' says the ghost, all afternoon, in different voices.",
            "failure": "It cancels the show. It cancels you. It won't give you back your socks.",
            "critical_failure": "It hadn't known that you had opinions. It's got some about you, and it's saved them up, and there are sixty years of them.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": -25},
        },
        {
            "label": "Sell tickets and stay off stage",
            "key": "sell_tickets_and_stay_in_the_wings",
            "description": "Art is nice, but rent needs paying.",
            "conduct": "selfish",
            "critical_success": "You sell the hall out twice. The clothes walk by themselves in the end, and it's much better, and nobody asks for their money back.",
            "success": "You do well out of it. The ghost asks what a 'cut' is, and you say it's a kind of sleeve.",
            "mild_success": "You sell eleven, and buy the ghost some thread. It's touched.",
            "mild_failure": "You sell tickets for the wrong night. The ghost does the whole show anyway, for a man with a broom.",
            "failure": "There's no model. There's a lot of booing. The wardrobe door's shut when you get home, and it stays shut, with your coat in it.",
            "critical_failure": "It finds the cash box. The next morning everything you own is beige.",
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
        },
    ],
}
