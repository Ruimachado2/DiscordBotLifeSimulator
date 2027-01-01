# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_maurice_in_the_shed [family_chaos/maurice_in_the_shed.py]: negotiate_with_maurice on high success (in 5 to 14 days)
# --- End of story links ---

# Your Room Is for Sale

EVENT = {
    "id": "family_room_sold",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "title": "Your Room Is for Sale",
    "description": (
        "You come home from school to find a stranger measuring your "
        "bedroom for curtains. Your little brother has listed it online "
        "as 'cosy box room, slightly haunted, owner rarely in'.\n\n"
        "It has already sold. The buyer is a retired magician called "
        "Maurice, and he's brought doves."
    ),
    "options": [
        {
            "label": "Negotiate with Maurice",
            "description": "He seems reasonable. For a man with doves.",
            "critical_success": "Maurice agrees to leave and teaches you a card trick that makes your brother's pocket money vanish into your pocket.",
            "success": "Maurice is charming and agrees to rent the shed instead. The doves are delightful neighbours.",
            "mild_success": "Maurice agrees to share. He gets the wardrobe. It's roomier than you'd think.",
            "mild_failure": "Maurice makes your bed disappear as a 'goodwill gesture'. It doesn't come back.",
            "failure": "Maurice saws you in half to 'settle the matter'. You're fine, but you're both furious.",
            "critical_failure": "Maurice moves in properly. The doves move in properly. You move into the bath.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 20},
            "money_lost": {"mild_failure": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Sell your brother's room back",
            "description": "Two can play at this.",
            "critical_success": "You sell his room to a very rich collector of football stickers. Your brother is horrified. You use the money to buy a beanbag.",
            "success": "His room sells in an hour. Your parents make you both undo it, but you made your point, and kept the deposit.",
            "mild_success": "His room sells, but only for a packet of crisps. It's the principle.",
            "mild_failure": "Nobody wants his room. It smells of feet. Your listing gets one-star reviews.",
            "failure": "Your parents find out first. You're grounded, and Maurice still has your room.",
            "critical_failure": "You accidentally list the whole house. It sells. Your parents find out at teatime.",
            "critical_failure_effects": {"stress": "=100"},
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Tell Mum",
            "description": "She will sort it. She sorts everything.",
            "critical_success": "Mum sorts it in four minutes, makes your brother apologise in writing and gives you his pudding for a month.",
            "success": "Mum refunds Maurice and grounds your brother. Justice, and your room back.",
            "mild_success": "Mum sorts it, but Maurice stays for tea every Sunday now. He's quite good company.",
            "mild_failure": "Mum is on Maurice's side. She thinks a magician in the house 'will be nice'.",
            "failure": "Mum thinks it's hilarious and tells everyone at work. Your brother is a family legend now.",
            "critical_failure": "Mum gets talking to Maurice, and by bedtime she's his new magician's assistant. You've lost the room and your mum.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Become a magician's apprentice",
            "description": "If you can't beat him, learn his tricks.",
            "critical_success": "You learn to pull doves out of anything. You perform at the school talent show and become the coolest teenager in town.",
            "success": "Maurice teaches you three tricks and gives your room back. You make your brother vanish for a whole afternoon.",
            "mild_success": "You learn one trick. It's a coin behind the ear. You do it to everyone, constantly.",
            "mild_failure": "Your first trick sets a dove free in the kitchen. It nests in the kettle.",
            "failure": "You get stuck in the vanishing cabinet for two days. Your family doesn't notice for most of it.",
            "critical_failure": "The sawing-in-half trick goes very wrong. Maurice said it was the easy one.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Sawn in half by a retired magician. He said it was the easy one",
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "You show Maurice your juggling and he gives you your room back on the spot, as a fellow professional. The doves clap.",
                    "mild_success": "You juggle. Maurice makes one ball vanish and you are still looking for it.",
                    "failure": "You juggle the doves, which is not what Maurice meant. He shuts you in the vanishing cabinet to think about it.",
                }
            ],
        },
    ],
}
