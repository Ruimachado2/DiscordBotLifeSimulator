# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_sandwich_convention [internet_fame/sandwichite_convention.py]: run_the_merch_stand on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_sandwich_convention, when "run_the_merch_stand" went well.

EVENT = {
    "id": "after_net_sandwich_convention",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_sandwich_convention",
        "option": "run_the_merch_stand",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["cult_following"]},
    "title": "Sandwitch Knock-Offs",
    "description": "Your SandwichCon merch sold wonderfully, and someone has noticed. A stall by the bus station is selling **suspiciously wobbly copies** of 'The Sandwich Knows' bags, at half the price.",
    "options": [
        {
            "label": "Have a word with the seller",
            "description": "Face to face, crust to crust",
            "critical_success": "He turns out to be a huge fan. He hands over his takings and asks to work for you.",
            "success": "He packs up with an apology and a small share.",
            "mild_success": "He agrees to sell them only on Mondays.",
            "mild_failure": "He sells you one before you can explain.",
            "failure": "He says you stole the idea from a sandwich, and the sandwich agrees.",
            "critical_failure": "The argument draws a crowd, the stall collapses and he says you pushed it.",
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Make a better range",
            "description": "Quality will out",
            "critical_success": "Your new aprons sell out before lunch. The copies sit unloved in the rain.",
            "success": "A smart new range and a tidy profit.",
            "mild_success": "They sell, slowly, to people who like a thick strap.",
            "mild_failure": "The copies of your new range are out by teatime.",
            "failure": "The ink runs and every customer goes home blue.",
            "critical_failure": "You order ten thousand, pay up front, and they arrive spelt 'Sandwhich'.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": -250},
        },
        {
            "label": "Sign the fakes",
            "description": "They're collectors' items now",
            "critical_success": "A signed wobbly bag is the rarest of all. People pay extra and the queue never ends.",
            "success": "You sign, they pay, everyone's happy.",
            "mild_success": "You sign for tips and get a few.",
            "mild_failure": "Your pen goes through the bag.",
            "failure": "The seller starts signing them as you, more neatly.",
            "critical_failure": "Devotees declare the signature a holy mark and take your pen, your hat and your sleeve.",
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
