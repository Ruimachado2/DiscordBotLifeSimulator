# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_tiny_bailiff [money_madness/tiny_bailiff.py]: ignore_the_letter on a loss (in 3 to 7 days)
# --- End of story links ---

# The Tooth Fairy Audit

EVENT = {
    "id": "money_tooth_fairy_audit",
    "stages": ["young_adult", "adult"],
    "title": "The Tooth Fairy Audit",
    "description": (
        "A small official-looking letter arrives with a glitter seal. It says the Tooth Fairy "
        "Revenue Office has detected 'irregularities' in your childhood. Apparently you were "
        "paid for eleven teeth and only had ten.\n\n"
        "They would like the money back, with interest. The letter is tiny and is signed in "
        "pencil."
    ),
    "options": [
        {
            "label": "Pay it back",
            "conduct": "honest",
            "description": "Honesty is the best policy.",
            "critical_success": "The Revenue Office is so impressed they cancel the interest and send you a certificate of good character with a gold star.",
            "success": "You pay a small amount and receive a polite receipt on a leaf.",
            "mild_success": "You pay and the sum comes out a little higher than expected, but the receipt is lovely.",
            "mild_failure": "They send a second letter saying the first payment was in the wrong coin.",
            "failure": "They accept the payment but add a late fee for the eleven days it took to arrive.",
            "critical_failure": "They count it all again and say you owe more. You owe a great deal more. The numbers are in glitter.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Dispute the count",
            "description": "You remember ten teeth. Probably.",
            "critical_success": "You produce your school dental record and the Revenue Office apologises. A fairy delivers a tiny cheque for the trouble.",
            "success": "Your argument is sound and the debt is wiped. Somebody scribbles 'sorry' on the back.",
            "mild_success": "The case is dropped, though they say they will 'keep an eye on you'.",
            "mild_failure": "The dispute goes to a tribunal of mice. They are inconclusive.",
            "failure": "The fairy auditor has photographic evidence of a tooth under your pillow when you were six. It was a pea.",
            "critical_failure": "The tribunal finds you guilty of 'suspected pea fraud'. You are asked to submit a longer statement.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "happiness": "+XS"},
            "money_gained": {"critical_success": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_dragon_tax_return"}]},
                    "success": "Anyone who has argued expenses with a dragon can handle a fairy. The debt is wiped and somebody scribbles 'sorry'.",
                    "failure": "The fairy auditor trained under your Tax Dragon. She has photographic evidence, and a small carbon copy.",
                }
            ],
        },
        {
            "label": "Ignore the letter",
            "description": "It's glitter. It'll go away.",
            "critical_success": "The letter dissolves in the recycling and nobody mentions it ever again. It was apparently addressed to somebody else.",
            "success": "A week passes and nothing happens. You sleep very well.",
            "mild_success": "A second letter comes, but it's mostly an advert for dental floss.",
            "mild_failure": "The glitter gets everywhere. It is on your toast and in your tea.",
            "failure": "A tiny bailiff appears on your windowsill and stands there with arms folded.",
            "critical_failure": "Your pillow is quietly emptied of every tooth-shaped thing. You find a small invoice where your head should be.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "+S", "happiness": "-XS"},
        },
        {
            "label": "Offer them a tooth",
            "description": "A fresh one. Possibly the eleventh.",
            "critical_success": "They accept it with delight, calling it the best-quality molar they have ever seen. The debt is wiped and a gift arrives the next day.",
            "success": "They take it, weigh it and say 'close enough'. The matter is closed.",
            "mild_success": "They accept the tooth but take a small deposit for the gum.",
            "mild_failure": "The tooth is not accepted, because it is clearly a mint.",
            "failure": "You are told that attempting to bribe the Revenue Office with a dental product is 'not unusual, but unwise'.",
            "critical_failure": "It turns out to be your actual tooth, and you now owe the fairies for the dentist as well.",
            "checks": {"social": 1, "health": 1},
            "effects": {"money": "+XS", "stress": "-S"},
        },
    ],
}
