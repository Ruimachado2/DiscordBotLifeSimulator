# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_school_pencil_case_inspection [school/after_school_pencil_case_inspection.py]: claim_it_is_an_art_project on a win (in 2 to 8 days)
#   after_school_pencil_case_inspection_badly [school/after_school_pencil_case_inspection_badly.py]: claim_it_is_an_art_project on a loss (in 2 to 8 days)
# --- End of story links ---

# The Pencil Case Inspection

EVENT = {
    "id": "school_pencil_case_inspection",
    "stages": ["teen"],
    "title": "The Pencil Case Inspection",
    "description": (
        "Mrs Pettigrew announces a surprise pencil case inspection. She walks "
        "the rows with a clipboard and a magnifying glass.\n\n"
        "Your pencil case contains one chewed biro, a conker and a pencil "
        "sharpener with no pencil. It also contains a sandwich you forgot."
    ),
    "options": [
        {
            "label": "Present it proudly",
            "description": "Be proud of the conker.",
            "critical_success": "Mrs Pettigrew admires the conker, awards you a gold star and pins your case up as an example of 'resourcefulness'.",
            "success": "She raises an eyebrow at the sandwich, then nods. Pass, with a note about the sandwich.",
            "mild_success": "She takes the sandwich, leaves the conker and gives you a slightly pitying look.",
            "mild_failure": "She counts the biros. There is one. The silence is very loud.",
            "failure": "She finds the sandwich and says it has been there since Easter. It's October.",
            "critical_failure": "The sandwich has developed a personality. It escapes, and the whole class sees it leave.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_eraser_economy", "option": "corner_the_market"}
                        ]
                    },
                    "success": "Mrs Pettigrew finds one strawberry eraser, left from your time as a tycoon, and quietly pockets it. Pass.",
                    "mild_success": "She sniffs, says it smells of old money and strawberries, and moves on.",
                    "failure": "A forgotten stash of erasers tumbles out. Mrs Pettigrew asks where a person gets so much currency.",
                }
            ],
        },
        {
            "label": "Borrow a pen from a neighbour",
            "description": "Quickly and quietly.",
            "critical_success": "Your neighbour hands over a full set of beautiful gel pens and a ruler. You pass very easily.",
            "success": "You borrow two pens and a rubber. Mrs Pettigrew is satisfied.",
            "mild_success": "You borrow one pen. It leaks, but it does count.",
            "mild_failure": "The neighbour wants it back at once and stares at you the whole time.",
            "failure": "The neighbour tells on you. You are penalised for 'borrowed equipment'.",
            "critical_failure": "The pen explodes ink down your shirt and the neighbour's. Two of you are marked down.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Eat the evidence",
            "description": "The sandwich is the problem.",
            "critical_success": "The sandwich turns out to be surprisingly good. Mrs Pettigrew admires your speed and gives you full marks.",
            "success": "It is gone in four bites. You feel fine and the inspection goes well.",
            "mild_success": "You finish it, mostly. There is a lingering taste of Easter.",
            "mild_failure": "It takes longer than you hoped and she catches you mid-bite.",
            "failure": "You feel a little unwell and spend the afternoon looking at the nurse's poster of a heart.",
            "critical_failure": "It was an egg and cress from last term. You are sent home with a note and a bucket.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "health": "-XS"},
        },
        {
            "label": "Claim it is an art project",
            "description": "Conkers can be art.",
            "critical_success": "Mrs Pettigrew is overcome and enters it into the school art show. It wins third prize in 'Mixed Media'.",
            "success": "She buys it, and the art teacher gives you a smile and a sticker.",
            "mild_success": "She says 'interesting' in a tone that could mean anything. You take it as a win.",
            "mild_failure": "She asks what the artist's message is. You say 'conkers'. She writes something down.",
            "failure": "She calls the art teacher, who says it is not hers. The truth comes out.",
            "critical_failure": "The art teacher calls it 'a copy of other people's work' in front of everyone. You never recover.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "money_gained": {"success": "+XS"},
        },
    ],
}
