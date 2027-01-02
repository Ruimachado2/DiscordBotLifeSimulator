# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_form_for_forms [bureaucracy/after_admin_form_for_forms.py]: forge_form_9_on_a_napkin on a loss (in 2 to 8 days)
#   after_admin_form_for_forms_well [bureaucracy/after_admin_form_for_forms_well.py]: forge_form_9_on_a_napkin on a win (in 2 to 8 days)
# --- End of story links ---

# The Form for the Form

EVENT = {
    "id": "admin_form_for_forms",
    "title": "The Form for the Form",
    "description": (
        "You need Form 9 to renew your library card. To get Form 9 you "
        "need to fill in Form 9a, the Application to Apply for Form 9.\n\n"
        "Form 9a must be submitted with a completed copy of Form 9. The "
        "woman behind the glass smiles at you. She has been waiting her "
        "whole career for someone to notice."
    ),
    "options": [
        {
            "label": "Fill in both at once",
            "description": "Two pens. One in each hand.",
            "critical_success": "You fill in both forms at the same time and the problem solves itself. The office gives you a round of applause and your library card on a small cushion.",
            "success": "Forms 9 and 9a cancel each other out and you're handed your library card. The woman looks almost disappointed.",
            "mild_success": "It works, but your card is issued in the name of 'Form 9a'. Close enough.",
            "mild_failure": "Your left hand writes in a different language from your right. Both forms are rejected for sounding rude.",
            "failure": "You're told you've now created Form 9b, and you must hand in three copies before you leave the building.",
            "critical_failure": "The forms fold themselves into a paper crane and fly out of the window. You're fined for releasing documents into the wild.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"intelligence": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Charm the woman behind the glass",
            "description": "Everyone loves a compliment about their stamp.",
            "critical_success": "She's so touched that she adopts you as her 'office favourite' and stamps everything you've brought with you, including your bus ticket.",
            "success": "You praise her stamp collection and she quietly slides your library card under the glass. Nobody saw anything.",
            "mild_success": "She warms up, a bit. She gives you a form that's only slightly less impossible.",
            "mild_failure": "She takes your compliment as a bribe and puts a little sticker on your file that says 'WATCH'.",
            "failure": "She reports you for 'attempted friendliness'. There's a form for that, too, and you have to fill it in.",
            "critical_failure": "It turns out she's the head of the whole department. Your name goes on a list. The list is laminated.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "admin_office_of_queues",
                                "option": "queue_properly_like_a_citizen",
                            }
                        ]
                    },
                    "success": "You met in the next town, at the back of a queue. She remembers you fondly and slides your library card under the glass.",
                    "failure": "She remembers you from the Office of Queues. There's a form for people who come back, and you have to fill it in.",
                },
            ],
        },
        {
            "label": "Forge Form 9 on a napkin",
            "conduct": "shifty",
            "description": "It's basically the same shape.",
            "critical_success": "The napkin is accepted, framed, and copied to make the new Form 9. Your name is printed at the bottom.",
            "success": "They don't even look at it. Your library card is in your hand within a minute.",
            "mild_success": "They accept it, but ask you to sign it again in ketchup to match.",
            "mild_failure": "The napkin has a coffee ring on it. They say it looks 'too official' and send you to the back of the queue.",
            "failure": "You're caught. You're banned from the library and, oddly, from the swimming baths.",
            "critical_failure": "Police who catch fake papers burst in. They're a bit too excited. You spend the afternoon being photographed with a napkin.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": 20},
        },
        {
            "label": "Give up and buy the books",
            "description": "Bookshops don't have forms.",
            "critical_success": "The bookshop owner is so charmed by your story that she gives you a stack of books for free and a cup of tea.",
            "success": "You buy three lovely books and read them in the park. No paperwork. Pure joy.",
            "mild_success": "The books are good, but one of them is about filling in forms. You can't escape.",
            "mild_failure": "The bookshop asks you to fill in a loyalty card application. You weep openly.",
            "failure": "You spend far too much and still can't find the book you wanted. It's only in the library.",
            "critical_failure": "The bookshop has been bought by the council. You need Form 9.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "intelligence": "+S", "money": "-S"},
        },
        {
            "label": "Point out that you were once dead",
            "description": "Surely the forms lapsed with you.",
            "critical_success": "The woman behind the glass has waited her whole career for this. There is a Form 0, for the returned. It renews your library card, your passport and one houseplant, free.",
            "success": "Your library card, she agrees, expired with you and must be replaced without paperwork. It's in your hand.",
            "mild_success": "She feels sorry for you, so you can skip Form 9a, but not Form 9.",
            "mild_failure": "She asks for proof of death. You've thrown it away.",
            "failure": "You're re-registered as dead while she looks it up. The library cancels your card out of respect.",
            "critical_failure": "She calls the Department of Records, and it starts all over again.",
            "conditions": {"experiences": ["declared_dead"]},
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Stamp Form 9 yourself",
            "key": "member_stamp_it",
            "description": "You know which drawer it lives in.",
            "critical_success": "You stamp Form 9, then abolish Form 9a while you're at it. The woman behind the glass asks for your autograph.",
            "success": "One thump and you're done. The library card is yours before the ink's dry.",
            "mild_success": "It's stamped, but with yesterday's date. The library lets it go.",
            "mild_failure": "You've brought the DOG LICENCE stamp by mistake. Your library card says it's had its injections.",
            "failure": "The woman behind the glass works upstairs from you, and doesn't care for queue-jumping.",
            "critical_failure": "Stamping your own form is a matter for a committee. You're the one who has to take notes.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
