# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ambition_fortune_made [ambitions/after_ambition_fortune_made.py]: buy_the_scouts_a_minibus on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A fortune made: people notice (fulfilled_fortune).

EVENT = {
    "id": "ambition_fortune_made",
    "weight": 3,
    "once": True,
    "conditions": {"flags": ["fulfilled_fortune"]},
    "title": "The Begging Queue",
    "description": "Word of your money has travelled. There's a queue at the door: a man with a plan for square eggs, the scout troop, and somebody who simply likes queues. **Everybody knows you can afford to say yes.**",
    "options": [
        {
            "label": "Back the square eggs",
            "description": "Somebody has to.",
            "critical_success": "The square eggs are a sensation. They stack. Your share arrives by the vanload.",
            "success": "The eggs sell to people with small fridges, and you do nicely.",
            "mild_success": "One egg in three comes out square. That is enough to turn a profit, and there are eggs.",
            "mild_failure": "The hens refuse. You're left with a very small press and no eggs.",
            "failure": "It's a man with a box and some sandpaper. Your money has gone on sandpaper.",
            "critical_failure": "The press explodes in your kitchen. You find shell behind things for a year.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"mild_failure": "-S", "failure": "-M", "critical_failure": "-L"},
        },
        {
            "label": "Buy the scouts a minibus",
            "description": "A proper one, with doors.",
            "critical_success": "The bus is named after you and toots whenever it passes. It passes often.",
            "success": "The scouts are thrilled, and the whole street waves as it goes by.",
            "mild_success": "It's second hand and smells of ferret, but they love it.",
            "mild_failure": "The bus stalls outside your house every week. Still, it's the thought.",
            "failure": "They park it across your drive. They're very grateful about it.",
            "critical_failure": "The brakes were extra. It ends up in the duck pond, on the evening news.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "happiness": "+L", "social": "+M"},
            "standing": {
                "success": {"neighbours": "+2"},
                "critical_success": {"neighbours": "+2"},
                "mild_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Pretend you're out",
            "description": "Curtains. Floor. Silence.",
            "critical_success": "The queue gives up and forms outside somebody else's. You find a tenner it dropped.",
            "success": "They believe you're away, and you get a whole quiet week.",
            "mild_success": "Most of them leave. The one who likes queues stays, politely.",
            "mild_failure": "The postie shouts that you're behind the sofa. You are.",
            "failure": "They camp. You live on crackers until Friday.",
            "critical_failure": "The fire brigade breaks the door in, worried. The queue follows them inside.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
