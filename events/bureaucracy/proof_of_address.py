# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_proof_of_address [bureaucracy/after_admin_proof_of_address.py]: pay_a_man_outside_to_fix_it on a loss (in 2 to 8 days)
#   after_admin_proof_of_address_well [bureaucracy/after_admin_proof_of_address_well.py]: pay_a_man_outside_to_fix_it on a win (in 2 to 8 days)
# --- End of story links ---

# Proof of Address

EVENT = {
    "id": "admin_proof_of_address",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Three Proofs of Address",
    "description": "The council wants three proofs of your address, all from the last three months, none of them a bank letter, none of them a phone bill, and one must be 'a bit surprising'.\n\nYou own a pizza menu, a library fine and a postcard from a seagull-themed seaside shop.",
    "options": [
        {
            "label": "Hand over the pizza menu",
            "description": "It does have your door number on it.",
            "critical_success": "The clerk is moved. Pizza menus, it seems, are the surprising one. She stamps everything and adds a voucher.",
            "success": "The clerk sighs, squints, and accepts the menu. She stamps all three before you can change your mind.",
            "mild_success": "The menu is accepted, but only because someone has written 'close enough' on a sticky note.",
            "mild_failure": "The menu is rejected on grounds of 'too much pepperoni'. You are told to come back with less.",
            "failure": "The clerk circles the pizza deal in red pen and sends you home with a form about it.",
            "critical_failure": "The menu is filed as evidence in a case about a different pizza. You are asked not to leave town for a fortnight.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "money_gained": {"critical_success": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "college_library_fine"}]},
                    "success": "The clerk asks for the library fine instead, sees it's about a moss book from 1994, and stamps everything very quickly.",
                    "failure": "She spots the library fine in your hand and quietly telephones somebody in soft shoes.",
                },
            ],
        },
        {
            "label": "Argue the seagull postcard is official",
            "description": "It was posted to you, technically.",
            "critical_success": "The seagull postcard is declared 'the most surprising proof the office has ever seen'. It is framed.",
            "success": "The postcard is accepted as the surprising one. The clerk wants to know where she can buy one.",
            "mild_success": "It counts for one and a half proofs, which the clerk rounds up out of tiredness.",
            "mild_failure": "The clerk reads the postcard aloud. It says 'wish you were here'. She says she does not.",
            "failure": "The postcard is rejected for having a drawing of a seagull in a hat, which is not an address.",
            "critical_failure": "The postcard turns out to be addressed to someone else entirely. You are now a person of interest in a seaside matter.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Go home and gather proper proof",
            "description": "Dig through every drawer you own.",
            "critical_success": "In the third drawer you find a letter so official it hums. The clerk accepts it with both hands.",
            "success": "You find two proper letters and a leaflet that counts as the surprising one. Done by teatime.",
            "mild_success": "You find enough, though one letter is mostly chewed. It is accepted as 'rustic'.",
            "mild_failure": "You find proof of an address you lived at six years ago. Close, but no.",
            "failure": "You turn the house upside down and find nothing, except a sock that has been missing since spring.",
            "critical_failure": "The great search buries you under a fallen tower of old post. It takes an hour to be found by yourself.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "stress": "-S"},
        },
        {
            "label": "Pay a man outside to fix it",
            "description": "He says he knows a guy in the office.",
            "critical_success": "The man is genuinely a retired clerk. He sorts it all in four minutes and wants only a flapjack.",
            "success": "He produces three sound documents from a briefcase. They look right and the office takes them.",
            "mild_success": "The papers pass, though one smells strongly of fish and chips.",
            "mild_failure": "The papers pass but cost more than you agreed, and the man looks pleased with himself.",
            "failure": "The papers are rejected because they are all the same document photocopied three times.",
            "critical_failure": "The man and his briefcase vanish while you are signing. The briefcase was empty and so now, mostly, are you.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "-S", "stress": "-S"},
        },
        {
            "label": "Look yourself up on the system",
            "key": "member_look_yourself_up",
            "description": "The council knows where you live. You're the council.",
            "critical_success": "You print your own record, all three proofs at once, and find a rebate nobody had mentioned.",
            "success": "There you are, three times over. The clerk can't argue with her own printer.",
            "mild_success": "You find yourself, spelt creatively. It'll do.",
            "mild_failure": "The system says you live at the bus depot. You print it anyway, and it's refused.",
            "failure": "You're logged looking yourself up, which isn't allowed. There's a talk about it.",
            "critical_failure": "You delete your own address by accident. You now live nowhere, officially.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
