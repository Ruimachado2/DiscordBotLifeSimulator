# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_pib_postcard [demon/pib_postcard.py]: any option except put_it_in_the_bin on a win (in 10 to 25 days)
# --- End of story links ---

# Pib comes back for a weekend, as a visitor this time.

EVENT = {
    "id": "demon_pib_weekend",
    "title": "Pib, Just for the Weekend",
    "once": True,
    "conditions": {"flags": ["banished_pib", "-demon_haunting"]},
    "after": [
        {
            "event": "demon_pib_postcard",
            "option": "send_him_a_biscuit",
            "outcome": "win",
            "in_days": [10, 25],
        },
        {
            "event": "demon_pib_postcard",
            "option": "write_him_a_long_letter",
            "outcome": "win",
            "in_days": [10, 25],
        },
    ],
    "description": "The doorbell rings, which is new: he used to come up through the floor. Pib is on the step with a tiny suitcase and a bunch of slightly smouldering flowers. 'You wrote back,' he mutters, or close enough. 'Two nights. I've brought my own towel. It's on fire.'",
    "options": [
        {
            "label": "Have him to stay",
            "description": "Two nights. Count them.",
            "critical_success": "It's lovely. He does one prank, asks permission first, and leaves a pot of underworld marmalade that never runs out before Friday.",
            "success": "A good weekend of cards and toast. He cries a little on leaving.",
            "mild_success": "Only the butter goes missing. That's progress.",
            "mild_failure": "He reorganises your socks by screaming.",
            "failure": "Two nights turns into five, and the towel burns through the floor.",
            "critical_failure": "He invites friends. You have met some of them before.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Give him a list of house rules",
            "description": "Rule one: no biting the post.",
            "critical_success": "He reads all forty, signs in glitter and keeps every one. He even does the bins.",
            "success": "He sticks to most of them and looks very pleased with himself.",
            "mild_success": "He finds a way round rule six and only does it once.",
            "mild_failure": "He has added rules of his own, for you.",
            "failure": "He eats the list.",
            "critical_failure": "The list turns out to be a binding contract, and you've broken rule one.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take him out for the day",
            "description": "Somewhere with plenty of screaming.",
            "critical_success": "The fairground. He screams properly all afternoon, wins you a giant prawn and tells the ride operator you're his best human.",
            "success": "Crazy golf. He cheats beautifully and you both have a great time.",
            "mild_success": "A quiet walk. He only sets one bench smoking.",
            "mild_failure": "He's thrown out of the garden centre within minutes.",
            "failure": "You pay for everything he breaks, which is a lot.",
            "critical_failure": "He releases every pedalo on the boating lake and blames your handwriting.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Say it isn't a good weekend",
            "description": "Through the letterbox, kindly.",
            "critical_success": "He understands completely, leaves the flowers and a voucher for one free haunting of anyone you like. You save it for a special day.",
            "success": "He nods bravely and goes to see his other friend, the one he made up.",
            "mild_success": "He leaves the towel, out of habit.",
            "mild_failure": "He sits on the step until teatime, sighing.",
            "failure": "He cries lava on your doormat.",
            "critical_failure": "He posts himself through the letterbox, piece by piece, to argue.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
