# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_electoral_roll_reminders [bureaucracy/after_admin_electoral_roll_reminders.py]: frame_the_please_letter on a win (in 2 to 8 days)
#   after_admin_electoral_roll_reminders_badly [bureaucracy/after_admin_electoral_roll_reminders_badly.py]: frame_the_please_letter on a loss (in 2 to 8 days)
# --- End of story links ---

# The Electoral Roll Reminders

EVENT = {
    "id": "admin_electoral_roll_reminders",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Electoral Roll Reminders",
    "description": (
        "A letter has come asking you to confirm who lives at your address. It says REPLY WITHIN 14 DAYS. "
        "The next one is slightly firmer. The one after that is in red and has a drawing of a clock on it.\n\n"
        "This morning there is a fourth letter, and it is just the single word 'Please'."
    ),
    "options": [
        {
            "label": "Fill it in properly",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "You fill it in and write ALIVE across the top in capitals, having learned your lesson. The letters stop.",
                    "mild_success": "The form is accepted, with a small query about whether you're still dead. You tick 'no' and hope.",
                    "failure": "The roll still has you down as dead. They write to your house to ask who's been filling in forms there.",
                }
            ],
            "description": "Dull, but it's over.",
            "critical_success": "You do it in five minutes and the council sends a thank-you card, which is a first.",
            "success": "A tidy job. The letters stop and the house feels lighter.",
            "mild_success": "You fill it in and get a confirmation. Then another confirmation of the confirmation.",
            "mild_failure": "You tick the wrong box and are now recorded as living with a Mr 'N/A'.",
            "failure": "You spell your own street wrong and the letters arrive for someone else's cat.",
            "critical_failure": "You accidentally register next door's dog, and a polling card arrives addressed to him.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Reply with a long complaint",
            "description": "Four letters is too many letters.",
            "critical_success": "Your complaint is read aloud at a meeting, and a clerk offers a small apology and a free pen.",
            "success": "Your letter is so thorough that the council stops writing out of sheer respect.",
            "mild_success": "You feel a bit better, and receive a leaflet on 'how we handle feedback'.",
            "mild_failure": "Your complaint is logged, which creates a fifth letter about your complaint.",
            "failure": "They reply with a form to fill in about the way you replied.",
            "critical_failure": "You use the wrong envelope and your angry letter goes to the electoral roll of a town in Wales.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "happiness": "+S"},
        },
        {
            "label": "Frame the 'Please' letter",
            "description": "It's the nicest thing the council has ever said to you.",
            "critical_success": "A friend sees the frame, finds it hilarious and buys you a drink to hear the whole story.",
            "success": "It looks good on the wall. You feel strangely appreciated.",
            "mild_success": "It makes a funny talking point, and the letters pause for a week.",
            "mild_failure": "The frame costs more than you meant, and nobody gets the joke.",
            "failure": "A fifth letter arrives that says 'Please, we beg you'. It goes in the frame too, and now you are worried.",
            "critical_failure": "The glass cracks on the nail and you cut your thumb, so now the joke comes with a very small injury.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "money": "-S"},
        },
        {
            "label": "Ignore the lot",
            "description": "The pile can age on the doormat.",
            "critical_success": "A clerk loses your file entirely and you are never contacted again.",
            "success": "The letters slowly stop, and you can see your floor again.",
            "mild_success": "You are left alone for now, but with a faint sense of doom.",
            "mild_failure": "A neighbour mentions the pile on your mat and does not stop looking at it.",
            "failure": "A man arrives to 'knock and check'. He has a bright vest and no sense of humour.",
            "critical_failure": "They send a letter of sheer disappointment. It is the worst one of all, and you read it twice.",
            "checks": {"stress": 1, "social": 1},
            "effects": {"stress": "+S", "happiness": "-S"},
            "standing": {"mild_failure": {"neighbours": "-1"}},
        },
    ],
}
