# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_grandad_cheque [money_madness/after_money_grandad_cheque.py]: ring_grandad_and_ask_for_the_money_by_bank_transfer on a win (in 2 to 8 days)
#   after_money_grandad_cheque_badly [money_madness/after_money_grandad_cheque_badly.py]: ring_grandad_and_ask_for_the_money_by_bank_transfer on a loss (in 2 to 8 days)
# --- End of story links ---

# Grandad's Cheque

EVENT = {
    "id": "money_grandad_cheque",
    "stages": ["teen", "young_adult", "adult"],
    "title": "A Cheque from Grandad",
    "description": "A birthday card arrives with a real paper cheque inside. In shaky handwriting, it is for 'a decent sum' of money. The date on it is next March.\n\nThe nearest bank is now a vape shop, and the cheque smells a little of mint.",
    "options": [
        {
            "label": "Find a bank that takes cheques",
            "description": "There must be one somewhere.",
            "critical_success": "You find the last desk in the county that takes cheques, and the worker says that, by luck, this one is worth double.",
            "success": "After a long bus ride you find a branch that cashes it. The clerk looks delighted to use the stamp.",
            "mild_success": "The cheque is cashed, but with a processing fee and a lecture on handwriting.",
            "mild_failure": "The branch closes as you reach the front of the queue. You go home with half a plan.",
            "failure": "The clerk cannot read the amount. It might be forty pounds, or four thousand, or a drawing of a duck.",
            "critical_failure": "The cheque is dated next March and the bank says to come back then. Your bus pass stops working on the way home.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": "+M", "stress": "+S"},
        },
        {
            "label": "Frame it and never cash it",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_great_aunt_will"}]},
                    "success": "It hangs next to the Hortensia paperwork in your wall of family money. Grandad rings, cries a little and sends another one.",
                    "failure": "You forget it and it goes out of date. Grandad, who has heard all about Great-Aunt Hortensia's parrot, pretends very hard not to mind.",
                }
            ],
            "description": "It's a sentimental thing.",
            "critical_success": "A visiting expert says the frame is worth more than the cheque. Grandad is thrilled to hear you hung it on the wall.",
            "success": "It looks lovely on the wall. Grandad rings and cries a little, and sends another one.",
            "mild_success": "It looks lovely, though you can't help noticing the electricity bill is also on the wall.",
            "mild_failure": "The frame costs more than the cheque and the nail goes into a pipe.",
            "failure": "You forget to cash it and the cheque goes out of date. Grandad pretends not to mind.",
            "critical_failure": "A moth eats the cheque. It is a very full moth, and it tells nobody.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "-S"},
        },
        {
            "label": "Ring Grandad and ask for the money by bank transfer",
            "description": "He will love that.",
            "critical_success": "Grandad takes a mobile phone class just for you. The cash arrives with a message in capital letters.",
            "success": "After a long call, Grandad reads out a number you hope is his account. The money turns up.",
            "mild_success": "Grandad sends the money, and also a photograph of his thumb.",
            "mild_failure": "Grandad sends the money to a charity for sheep by mistake. They send you a thank you note.",
            "failure": "The call lasts an hour and ends in a long talk about his bins.",
            "critical_failure": "Grandad is cross and hangs up. The next card has a drawing of a very small cheque.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "stress": "+S"},
            "money_gained": {"mild_success": "+M", "success": "+M", "critical_success": "+M"},
        },
        {
            "label": "Take the cheque to a shop that sells pens",
            "description": "They look the type.",
            "critical_success": "The shop owner is a cheque collector and pays you cash for it, plus a free pen.",
            "success": "The shopkeeper gives you cash for it himself, and keeps a small amount for 'the trouble'.",
            "mild_success": "The shopkeeper gives you half in cash and half in notebooks.",
            "mild_failure": "The shop has no idea what a cheque is and offers you a pen in exchange.",
            "failure": "The shopkeeper takes the cheque to check it, and takes a very long time.",
            "critical_failure": "The shopkeeper vanishes into the back with it. The shop is, by tea time, a sign saying 'Back Soon'.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "stress": "+S"},
        },
    ],
}
