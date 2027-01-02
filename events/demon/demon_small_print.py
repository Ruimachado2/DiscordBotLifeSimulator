# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_bargain [demon/demon_bargain.py]: sign_without_reading_it on a win (in 6 days)
# May book:
#   demon_pib_postcard [demon/pib_postcard.py]: rip_up_the_contract on a win (in 10 to 30 days), if its conditions hold
# --- End of story links ---

# Follows "Sign without reading it" in demon_bargain.py: the clause he told you to ignore.

EVENT = {
    "id": "demon_small_print",
    "title": "Clause Fourteen",
    "description": (
        "Pib is standing on the kitchen table in his tiny suit, holding the glittery "
        "contract and a very small pair of reading glasses.\n\n"
        "'Clause fourteen,' he says. 'Subsection B. The bit I told you to ignore. "
        "You did ignore it, for six whole days. Now it's due.'"
    ),
    "followup_only": True,
    "conditions": {"flags": ["demon_haunting"]},
    "options": [
        {
            "label": "Honour the clause",
            "description": "A deal is a deal. Even a demon's.",
            "critical_success": "The clause turns out to be 'one cup of tea'. Pib cries a bit and calls it the best contract he's ever written.",
            "success": "The clause is 'a small favour on a day of his choosing'. You wash the demon's tiny socks and he's so pleased he forgives a different clause.",
            "mild_success": "The clause is 'sponsor a haunted pumpkin'. It costs a bit, and you now have a pumpkin that follows you.",
            "mild_failure": "The clause is 'hold his coat for a month'. It's a very small coat and it's still bigger than your ego.",
            "failure": "The clause is 'one year of your sneezes'. Every sneeze is announced, loudly, by Pib.",
            "critical_failure": "The clause is 'your eyebrows, until further notice'. People still know who you are, but it takes them a while.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
            "money_lost": {"mild_success": "-S"},
        },
        {
            "label": "Argue that the clause is unenforceable",
            "description": "You've watched a lot of courtroom dramas.",
            "critical_success": "You argue so well that Pib asks if you'd like a job at the demon legal department. You turn it down. The contract is torn up.",
            "success": "After an hour and two pots of tea, Pib agrees that clause fourteen was 'more of a wish'.",
            "mild_success": "He lets you off clause fourteen but keeps clause fifteen, which turns out to be about biscuits.",
            "mild_failure": "Pib sighs and brings out a laminated flowchart. You lose the argument in four steps.",
            "failure": "You lose the argument and he invoices you for his time.",
            "critical_failure": "You accidentally agree to two more clauses while arguing. One is about your knees.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
        },
        {
            "label": "Pay him to forget it",
            "description": "He loves a bribe. He'd never admit that.",
            "critical_success": "He takes a very small bribe and gives you a very large receipt. You never see clause fourteen again.",
            "success": "Pib accepts a bag of sweets and says the clause 'seems to have mislaid itself'.",
            "mild_success": "It costs a bit, and Pib reads the receipt out loud. Twice.",
            "mild_failure": "He takes the bribe and then the clause anyway. 'Both can be true,' he says.",
            "failure": "The bribe doesn't cover the interest. He's invented interest.",
            "critical_failure": "He takes the bribe, and the sweets, and your lunch. And the clause.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "failure_effects": {"money": "-M", "stress": "+M"},
        },
        {
            "label": "Rip up the contract",
            "description": "Glitter everywhere.",
            "critical_success": "The contract bursts into harmless sparks and Pib is so impressed he packs up and goes. He leaves a polite note.",
            "success": "You tear it in half. There's a lot of glitter and a small, offended gasp. Pib goes home.",
            "mild_success": "It tears, but the glitter gets in everything. Pib moves out, and you find glitter for months.",
            "mild_failure": "The contract won't tear. It folds itself neatly and goes back in the drawer.",
            "failure": "You rip it up and it reforms, with a clause about ripping up contracts.",
            "critical_failure": "The contract bites you. Pib says that's in the small print too.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S", "stress": "+M"},
            "sets": {"flags": ["-demon_haunting", "banished_pib"]},
        },
    ],
}
