# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   eviction [crisis/eviction.py]: ask_family_for_help on a win (in 7 days)
# --- End of story links ---

# Follows "Ask family for help" in eviction.py: the help comes with a ledger.

EVENT = {
    "id": "crisis_family_wants_it_back",
    "title": "The Family Ledger",
    "description": (
        "A thick envelope arrives with your mother's handwriting on it. Inside is a "
        "neat table headed 'MONEY LENT (NOT GIVEN)', a second table headed 'SUGGESTED "
        "REPAYMENT SCHEDULE' and a small sticker of a smiling sun.\n\n"
        "It is a very warm, very organised demand."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Pay it back in instalments",
            "description": "A bit each month, paid by your bank automatically. Sticker optional.",
            "critical_success": "You pay the first instalment early and your gran sends back a card with ten pounds in it that says 'for your pride'. The ledger is closed and the family is rather proud.",
            "success": "You set up the monthly payment and tick the first box. Mum ticks it too, in green.",
            "mild_success": "You pay, but you're one instalment short and have to promise the next one 'by the weekend'.",
            "mild_failure": "The first payment bounces. Mum calls to ask, very gently, whether you're eating.",
            "failure": "You miss two instalments. Your brother is now involved and has made a chart.",
            "critical_failure": "You pay the wrong person. Your aunt now has the money and a lot of questions, and the family group chat is very busy.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Do chores and babysit instead",
            "description": "Repay in labour. Every Saturday, for as long as it takes.",
            "critical_success": "The kids adore you, the shed gets cleared, and Dad rips the page out of the ledger and gives you a lift home.",
            "success": "You spend the weekend with a mop and two small cousins. The ledger gets a lot of ticks.",
            "mild_success": "You do the chores, but you're also made to join the family quiz. It takes all day.",
            "mild_failure": "You scrub half the garage, hurt your back and cry a little in the car.",
            "failure": "You lose a cousin for forty minutes. Everyone is very understanding in a way that feels like a punishment.",
            "critical_failure": "You flood the utility room and the repair bill goes into a new, bigger ledger.",
            "checks": {"social": 1, "health": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+S", "stress": "-S", "fitness": "+XS"},
            "failure_effects": {"health": -15, "stress": "+M"},
        },
        {
            "label": "Take them all out for a thank-you dinner",
            "description": "Nobody can send a ledger to a family that has been fed.",
            "critical_success": "Dinner is wonderful. Mum cries, Dad pays 'because it's tradition', and the ledger disappears for good.",
            "success": "Everyone has dessert. The ledger gets forgotten under a gravy boat.",
            "mild_success": "It's a nice evening, but Gran spends the whole meal adding up the bill out loud.",
            "mild_failure": "Your card is declined at the end. Your brother pays, and has been smiling ever since.",
            "failure": "The restaurant is wrong, the food is wrong, the bill is wrong. The ledger gets a new column for it.",
            "critical_failure": "Dessert is on fire. So is your nephew. Everyone is fine, but the restaurant has banned you for life.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+M", "money": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_split_the_bill"}]},
                    "success": "You've learnt from Marguerite: you pay before anyone finds a calculator. The ledger is forgotten under a gravy boat.",
                    "failure": "Your brother has brought a highlighter. He did not have the second bread basket, and it's going in the ledger.",
                }
            ],
        },
        {
            "label": "Pretend you never got the envelope",
            "conduct": "shifty",
            "description": "The post has been terrible lately.",
            "critical_success": "Mum assumes the post office lost it and sends a second copy, with a sticker of a smiling cloud. She forgets to chase it.",
            "success": "Nobody asks. Next month there's a birthday and the whole thing is forgotten.",
            "mild_success": "A few weeks later Dad mentions it, once, on the phone, and then asks about the weather.",
            "mild_failure": "A second envelope arrives, and you have to sign for it. You do, with a heavy heart.",
            "failure": "Your mum turns up in person with the ledger and stays for tea.",
            "critical_failure": "She brings the ledger to Sunday lunch and reads it out, line by line, to everyone, including the vicar.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
