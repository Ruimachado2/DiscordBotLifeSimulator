# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_lottery_ticket [money_madness/after_money_lottery_ticket.py]: hand_the_found_ticket_to_the_stranger on a win (in 2 to 8 days)
#   after_money_lottery_ticket_badly [money_madness/after_money_lottery_ticket_badly.py]: hand_the_found_ticket_to_the_stranger on a loss (in 2 to 8 days)
# --- End of story links ---

# The Lottery Ticket

EVENT = {
    "id": "money_lottery_ticket",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.5,
    "title": "The Lottery Ticket",
    "description": (
        "The corner shop has a new sign: 'TONIGHT'S JACKPOT: STUPIDLY "
        "LARGE'. The shopkeeper winks at you. A stranger outside is "
        "muttering lucky numbers at a pigeon.\n\n"
        "On the pavement, right by your foot, lies a crumpled ticket "
        "nobody seems to own."
    ),
    "options": [
        {
            "label": "Buy a lottery ticket",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_crew"]},
                    "success": "Four numbers come up! A tidy win. Gary texts to ask if this means he can stop planning. It does not.",
                    "failure": "Not a single number. Gary says this proves the marrow is the only sensible investment.",
                }
            ],
            "description": "Somebody has to win. Statistically, not you.",
            "critical_success": (
                "Every number matches. Every single one. You scream so loudly "
                "the shopkeeper drops a tray of scotch eggs. The JACKPOT is "
                "yours, and your bank app has to be restarted to fit the zeros."
            ),
            "success": (
                "Four numbers come up! It's not the jackpot, but it's a tidy "
                "win, and you spend the evening practising your rich-person "
                "laugh."
            ),
            "mild_success": (
                "Three numbers. You win a small prize and a free ticket, "
                "which you frame. Half a thrill, but a thrill."
            ),
            "mild_failure": (
                "Two numbers, one of which you swear was nearly a third. "
                "You win nothing and argue with the TV about it."
            ),
            "failure": (
                "Not a single number. The winning balls seem to have been "
                "chosen specifically to avoid you. The ticket goes in the bin."
            ),
            "critical_failure": (
                "You pick the exact numbers that win... last week. The "
                "shopkeeper laughs until a sausage roll comes out of their "
                "nose. You are haunted by it for days."
            ),
            "checks": {"happiness": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
            "critical_success_effects": {"money": 5000, "happiness": 25},
            "critical_failure_effects": {"stress": 25},
            "money_gained": {"mild_success": "+S", "success": "+L"},
        },
        {
            "label": "Buy a scratchcard instead",
            "description": "Instant disappointment, or instant glory.",
            "critical_success": (
                "You scratch three golden pineapples and the card starts "
                "playing a little tune. A BIG instant win. The shopkeeper "
                "makes you sign a giant cheque and pose with a pineapple."
            ),
            "success": (
                "Three matching cherries! A proper little win, paid out in "
                "coins that you stack lovingly on the counter."
            ),
            "mild_success": (
                "You win your money back plus enough for a chocolate bar. "
                "You eat the chocolate bar immediately. Balance restored."
            ),
            "mild_failure": (
                "Two cherries and a lemon. The lemon looks smug. You win "
                "nothing but a grey thumbnail."
            ),
            "failure": (
                "Nothing. You scratch the back too, just in case. Still "
                "nothing, plus the small print, which you now know by heart."
            ),
            "critical_failure": (
                "You scratch so hard you go through the card, the counter "
                "and your dignity. The shopkeeper bans you from the "
                "scratchcard aisle for life."
            ),
            "checks": {"happiness": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
            "critical_success_effects": {"money": 1000},
            "critical_failure_effects": {"stress": 20, "social": -10},
            "money_gained": {"mild_success": "+XS", "success": "+S"},
        },
        {
            "label": "Hand the found ticket to the stranger",
            "description": "Good karma is a sort of currency.",
            "critical_success": (
                "The stranger checks the ticket and it's a JACKPOT winner. "
                "They burst into tears, hug you, the pigeon and the "
                "shopkeeper, and insist on splitting the prize with you."
            ),
            "success": (
                "The stranger is so moved they buy you a coffee and tell "
                "everyone in the queue you're a saint. You feel wonderful."
            ),
            "mild_success": (
                "The stranger thanks you, then asks for your lucky numbers "
                "too. Half a warm glow, half a strange conversation."
            ),
            "mild_failure": (
                "The stranger stares at the ticket, then at you, and "
                "accuses you of trying to sell it to them. Awkward."
            ),
            "failure": (
                "The stranger thinks it's a scam and calls their cousin, who "
                "is apparently 'a lawyer'. You walk away very quickly."
            ),
            "critical_failure": (
                "The ticket wins the JACKPOT. The stranger shrieks, sprints "
                "off without a word and appears on the news that night "
                "buying a yacht. Your happiness leaves with them."
            ),
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "critical_success_effects": {"money": 2500},
            "critical_failure_effects": {"happiness": "=0"},
        },
        {
            "label": "Walk past and keep your money",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_pulled_off"]},
                    "success": "You walk past. You've had your jackpot: it was marrow-shaped. Your money stays exactly where it is.",
                    "failure": "Your neighbour wins a modest prize and won't stop talking about it. You can't mention your own big win to anyone, ever. It's agony.",
                }
            ],
            "description": "The only guaranteed win is not playing.",
            "critical_success": (
                "Smug about not gambling, you put your hands in your coat "
                "pocket and find a winning ticket you bought two years ago. "
                "It's still valid. The universe rewards restraint."
            ),
            "success": (
                "You walk past the shop with a calm, wise expression. Your "
                "money stays exactly where it is, and so does your peace."
            ),
            "mild_success": (
                "You keep your money, though you do check the results that "
                "night. Just to be sure. You feel half wise."
            ),
            "mild_failure": (
                "You spend the evening wondering 'what if'. You know what "
                "if: nothing. But still, what if."
            ),
            "failure": (
                "Your neighbour wins a modest prize and won't stop talking "
                "about it over the fence. You smile through gritted teeth."
            ),
            "critical_failure": (
                "Your usual numbers come up. The numbers you always play. "
                "The one week you didn't. You lie on the kitchen floor for "
                "an hour."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "critical_success_effects": {"money": 500},
            "critical_failure_effects": {"stress": 30},
            "critical_success_sets": {"flags": ["mood_smug"]},
        },
    ],
}
