# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_passport_photo_smile [bureaucracy/after_admin_passport_photo_smile.py]: argue_the_rules on a win (in 2 to 8 days)
#   after_admin_passport_photo_smile_badly [bureaucracy/after_admin_passport_photo_smile_badly.py]: argue_the_rules on a loss (in 2 to 8 days)
# --- End of story links ---

# The Passport Photo

EVENT = {
    "id": "admin_passport_photo_smile",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Passport Photo",
    "description": (
        "Your passport photo has been rejected. The letter says you have 'an expression'. It has been circled in red pen and underlined twice.\n\n"
        "The booth in the post office has a stool, a curtain and a sign that says 'Neutral. Mouth closed. Eyes open.' You have never been neutral in your life."
    ),
    "options": [
        {
            "label": "Practise a blank face",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "You do the face you wore while you were legally dead. It's flat, grey and flawless, and it matches your file exactly. Accepted.",
                    "mild_success": "Your blank face is a touch too convincing for someone with your history. The clerk checks you have a pulse, then accepts it.",
                    "failure": "The camera matches your face to a death certificate. The clerk offers you a mint and his condolences.",
                }
            ],
            "description": "Think of beige.",
            "critical_success": "Your blank face is so perfect the machine prints three copies and a certificate. The clerk calls you 'a natural'.",
            "success": "The photo is flat, grey and flawless. You look like you owe someone money. It is accepted.",
            "mild_success": "The photo is accepted after one more attempt. You look mildly alarmed, but it is within the rules.",
            "mild_failure": "The photo shows you looking slightly to the left, as if hearing something. It is rejected again.",
            "failure": "Your blank face looks like a hostage video. The clerk offers you a mint.",
            "critical_failure": "You practise so hard you forget how to smile. Friends are concerned for a week.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Argue the rules",
            "description": "You have read the guidance.",
            "critical_success": "You cite the guidance so well that the clerk apologises and the passport office writes you a letter of thanks.",
            "success": "You point out the rule they have misread. The clerk sighs, reads it and accepts the photo.",
            "mild_success": "After a long chat, they accept the photo with a note on your file saying 'enthusiastic'.",
            "mild_failure": "The clerk quotes a different rule and you lose because of one comma.",
            "failure": "The clerk calls a supervisor. The supervisor calls a lawyer. You are on first-name terms with all three.",
            "critical_failure": "Your argument is recorded as a formal complaint against yourself. You must fill in the form for that too.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "social": "+XS", "stress": "+XS"},
        },
        {
            "label": "Use a photo of the dog",
            "description": "Next door's dog has a beautiful neutral face.",
            "critical_success": "The passport office approves it, and the dog receives a passport of its own. You both travel in good spirits.",
            "success": "It slips through because the clerk is on a tea break. You and the dog are legally the same person for a month.",
            "mild_success": "The clerk looks at it, looks at you and says 'fair'. You get a stern letter.",
            "mild_failure": "The clerk rejects it, politely, and tells you the dog has a nicer expression than you.",
            "failure": "You are accused of fraud by a man in a lanyard. The dog is unaffected.",
            "critical_failure": "The dog is issued a passport. You are not. You have to ask a dog for permission to travel.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "+XS", "money": "-XS"},
        },
        {
            "label": "Pay for a professional photographer",
            "description": "Seventy pounds, with a free keyring.",
            "critical_success": "The photographer makes you look like an important leader. The passport officer asks for a copy to frame.",
            "success": "The photo is crisp, neutral and flattering. You leave feeling mildly distinguished.",
            "mild_success": "The photo is good but you are wearing the keyring on your lapel. It is accepted anyway.",
            "mild_failure": "The photographer talks you into a smile 'for the memories', which is not allowed.",
            "failure": "You pay seventy pounds and the photo is still rejected. The photographer says it's your face.",
            "critical_failure": "The photographer mixes you up with another customer and the photo is of a stranger. You have lost seventy pounds and a keyring.",
            "checks": {"money": 1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-S"},
        },
        {
            "label": "Send in the empty chair",
            "description": "That's how your photos come out anyway. It looks just like you.",
            "critical_failure": "They rule that the chair may travel and you may not.",
            "failure": "Rejected: the chair is smiling.",
            "mild_failure": "They want the chair's signature.",
            "mild_success": "A clerk shrugs and stamps it.",
            "success": "The best passport photo ever taken. Nothing to criticise.",
            "critical_success": "You're issued a passport for life, and there's a lot of it.",
            "conditions": {
                "form": "vampire",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
