# Starts the shopkeeper hunt (data/wanted.py): walking out with the shopping.

EVENT = {
    "id": "wanted_self_checkout",
    "title": "The Self-Checkout Is Broken",
    "description": (
        "The self-checkout at the corner shop has crashed. The screen just says "
        "'PLEASE WAIT FOR ASSISTANCE' while a full trolley of shopping sits there, "
        "unscanned. The shopkeeper is in the back, arguing with a delivery driver.\n\n"
        "Nobody is watching. Well. One camera. And the shopkeeper's dog."
    ),
    "options": [
        {
            "label": "Wait patiently and pay",
            "description": "You are a good citizen. Mostly.",
            "critical_success": "The shopkeeper is so touched by your honesty he gives you the shopping half price and a loyalty card with a gold star.",
            "success": "You wait, you pay, the shopkeeper nods at you with deep respect. You feel strangely powerful.",
            "mild_success": "You wait twenty minutes. You pay. Nobody thanks you. Still, your conscience is clean.",
            "mild_failure": "You wait so long your frozen peas thaw. The shopkeeper charges you for them anyway.",
            "failure": "The machine reboots, charges you twice and prints a receipt three metres long.",
            "critical_failure": "You wait an hour. The shopkeeper finally comes out, sees you, and assumes you were stealing. You're not, but you'll never shop here in peace again.",
            "checks": {"stress": -1},
            "effects": {"money": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Push the trolley straight out the door",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_shopkeepers_stick"]},
                    "success": "You roll out past the till where he used to keep his stick. You've still got it. He saw you, and he's been waiting for a rematch.",
                    "failure": "The shopkeeper catches you at the door with a new, longer stick. You pay double and your photo goes back up behind the till.",
                }
            ],
            "description": "Free shopping. What could possibly go wrong?",
            "critical_success": "You stroll out with a trolley of luxury snacks and a bottle of fancy olive oil. Behind you, a faint voice: 'I KNOW YOUR FACE'. You're wanted, but you're eating well.",
            "success": "You make it out and round the corner with the whole trolley. The shopkeeper saw you. He will remember. You're now wanted by the shopkeeper.",
            "mild_success": "You get out with half a trolley before the dog notices. The shopkeeper saw your face. You're wanted by the shopkeeper.",
            "mild_failure": "The dog blocks the door and growls until the shopkeeper arrives. You pay for everything, plus a 'dog fee'.",
            "failure": "The shopkeeper catches you at the door. You pay double and your photo goes up behind the till.",
            "critical_failure": "The trolley wheel jams, you fall into a display of tinned tomatoes, and the shopkeeper fines you for every single tin.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "money": "+M"},
            "failure_effects": {"money": "-M", "social": "-S"},
            "sets": {"flags": ["wanted_shopkeeper"]},
        },
        {
            "label": "Fix the machine yourself",
            "description": "You've seen people do this on the internet.",
            "critical_success": "You fix it, and it starts giving you change you never paid in. The shopkeeper offers you a job on the spot.",
            "success": "A firm whack and a reboot later, the machine works. The queue behind you applauds.",
            "mild_success": "It works, though it now speaks only French. Good enough.",
            "mild_failure": "The screen goes black. Then it starts playing a video of a cat. You back away slowly.",
            "failure": "You set off every alarm in the shop. Everyone stares at you while you pay.",
            "critical_failure": "The machine sparks, the lights go out and a small fire starts in the crisps aisle. You pay for the crisps.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS", "failure": "-S"},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Leave your shopping and walk away",
            "description": "You don't need food. Food needs you.",
            "critical_success": "On the way home you find a twenty-pound note and a café with free samples. Fate rewards the patient.",
            "success": "You get chips instead. A better evening, honestly.",
            "mild_success": "You go home and eat cereal for dinner. It's fine.",
            "mild_failure": "There's nothing at home but a lemon and some mustard. You eat them sadly.",
            "failure": "You come back later and the shop is closed. You go to bed hungry.",
            "critical_failure": "Hungry and cross, you buy a kebab from a van that should not be selling kebabs. You regret it all night.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-XS", "happiness": "-S"},
            "money_lost": {"critical_failure": "-XS", "success": "-XS"},
            "money_gained": {"critical_success": 20},
        },
    ],
}
