# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_dear_the_occupier [bureaucracy/after_admin_dear_the_occupier.py]: write_back_sarcastically on a loss (in 2 to 8 days)
#   after_admin_dear_the_occupier_well [bureaucracy/after_admin_dear_the_occupier_well.py]: write_back_sarcastically on a win (in 2 to 8 days)
# --- End of story links ---

# Dear The Occupier

EVENT = {
    "id": "admin_dear_the_occupier",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Dear The Occupier",
    "description": (
        "A letter arrives addressed to 'The Occupier'. It says that if you do not prove within seven days that you are the occupier, the occupier will be 'reassigned'.\n\n"
        "It does not say what you will be reassigned to. It does include a form and a very small pencil."
    ),
    "options": [
        {
            "label": "Fill in the form",
            "description": "Name, address, a drawing of yourself.",
            "critical_success": "Your drawing of yourself is so good that the council frames it. You are declared the Occupier, with a certificate and a lovely stamp.",
            "success": "The form is accepted and a second letter confirms you are the occupier, as far as anyone can tell.",
            "mild_success": "The form is accepted, though your drawing is described as 'optimistic'. You are provisionally the occupier.",
            "mild_failure": "You fill it in with the tiny pencil and the lead snaps. The form is marked 'illegible' and sent back.",
            "failure": "You tick the wrong box and are now the Occupier of a different address. A very confused man at number 9 sends it back.",
            "critical_failure": "You accidentally declare yourself the former occupier. A new letter arrives for 'The Previous Occupier', and they are not happy.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Write back sarcastically",
            "description": "Of course you are the occupier. Look at the state of the place.",
            "critical_success": "Your reply is so funny the council print it in the staff newsletter. They write to apologise, and enclose a voucher.",
            "success": "The reply is passed round the office and read aloud twice. They drop the case with a short, stiff note.",
            "mild_success": "Nobody laughs, but the case is closed quietly. You feel good about it for an afternoon.",
            "mild_failure": "They write back to say sarcasm is not on the approved list of proofs. They ask for a gas bill.",
            "failure": "They reply with the same letter, but this time it is typed in capitals and with a stern border.",
            "critical_failure": "The reply is filed as a formal complaint against yourself. You are invited to a hearing about it, in an office with no windows.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "money_gained": {"critical_success": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_postal_redirect_mix_up"}]},
                    "success": "You suggest they write to Dennis of Hull, who has handled your post before and has time. They drop the case.",
                    "failure": "They reply that according to their records the occupier is now a Mr Pocock. You argue this for weeks.",
                },
            ],
        },
        {
            "label": "Stand on the doorstep",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "The postman confirms he's seen you at the address, and, as he puts it, 'looking much better than last time you were dead'. That counts.",
                    "failure": "You stand there all day. The postman, who still believes the letter about your death, refuses to look at you.",
                }
            ],
            "description": "Visibly occupy the premises until further notice.",
            "critical_success": "A passing official sees you standing there with great dignity, nods and stamps a form on your doorstep. You are the occupier, officially, in the rain.",
            "success": "After three hours the postman confirms he has seen you at the address. That counts as a witness.",
            "mild_success": "A neighbour waves. It is not an official witness, but it makes you feel better.",
            "mild_failure": "It starts to drizzle. You stand there a bit longer, then go in for a sandwich.",
            "failure": "You stand there all day and nobody comes. You are cold, damp and still not certified.",
            "critical_failure": "You stand there so long that the pigeons start treating you as part of the architecture. Someone leaves you a ten pence tip.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "social": "+XS"},
            "money_gained": {"critical_failure": 1},
        },
        {
            "label": "Ignore it entirely",
            "description": "Let the occupier be reassigned. See what happens.",
            "critical_success": "Nothing happens at all. Eleven months later a cheque for 'unclaimed occupation' arrives, and you hold it up to the light.",
            "success": "Nothing happens. A reminder arrives, then another, then a very polite one. Then they stop.",
            "mild_success": "A second letter arrives, and you ignore that one too. Silence follows, mostly.",
            "mild_failure": "A third letter arrives and says you have been reassigned to the second bedroom. You are not sure what that means.",
            "failure": "A man arrives with a tape measure and says he is here to reassign you. He leaves after a long look at the sofa.",
            "critical_failure": "The occupier is reassigned. The next day you find a stranger in your dressing gown, locking your own front door from the inside.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
