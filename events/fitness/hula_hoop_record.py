# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fitness_pat_comes_calling [fitness/pat_comes_calling.py]: enter_the_hoop_off on a win (in 6 to 16 days)
# --- End of story links ---

# The Hula Hoop Record

EVENT = {
    "id": "fitness_hula_hoop_record",
    "once": True,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Hula Hoop Record",
    "description": (
        "A flyer at the leisure centre announces the Annual Hoop-Off. The "
        "record is forty-one minutes, held by a woman called Pat who has "
        "not been beaten since 1998.\n\n"
        "There is a free hoop on the desk. It seems rude not to."
    ),
    "options": [
        {
            "label": "Enter the Hoop-Off",
            "description": "Hips at the ready.",
            "critical_success": "You hoop for forty-three minutes without a wobble and take the record. Pat shakes your hand, then retires from public life with dignity.",
            "success": "You last thirty-five minutes and finish second, with a trophy the size of an egg cup. Your hips will remember it.",
            "mild_success": "You manage twenty minutes, enough for a polite round of applause and a squash.",
            "mild_failure": "The hoop drops at the six-minute mark and rolls under a stack of chairs. You fetch it with great shame.",
            "failure": "You hoop for two minutes and then hurt a muscle near your middle. Pat does not even look up.",
            "critical_failure": "The hoop flies off your waist and knocks the trophy table. The egg cups roll in every direction.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+L", "happiness": "+M", "health": "-S"},
        },
        {
            "label": "Practise in the garden first",
            "description": "Neighbours may see. Let them.",
            "critical_success": "After a week of daily hooping you can do tricks. The neighbours leave you a note reading, in block capitals, 'WELL DONE'.",
            "success": "You get quite good at it and your waist gets some exercise for once. You feel surprisingly bendy.",
            "mild_success": "You find a rhythm after ten days and manage a good three minutes. It is a start.",
            "mild_failure": "You keep dropping it at the same point in the music. A cat watches from the fence, not impressed.",
            "failure": "The hoop bounces off your knee, goes over the fence and ends up in the neighbour's pond.",
            "critical_failure": "You spin so enthusiastically you hit the washing line and bring down a week of laundry onto the grass.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "stress": "+XS", "happiness": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Judge instead",
            "description": "Clipboard, serious face.",
            "critical_success": "Your fair and stirring commentary makes the Hoop-Off the event of the year. They ask you to judge every year.",
            "success": "You score with great authority and are thanked afterwards by three tearful competitors.",
            "mild_success": "You hold a clipboard and nod. Nobody argues with the clipboard.",
            "mild_failure": "You give a nine to a hoop that fell, and a man in leggings is so angry that he nearly attacks you.",
            "failure": "You lose count of the minutes and the winner is announced twice, once each.",
            "critical_failure": "You are hit on the head by a stray hoop and rule the contest a draw by shouting.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_galas_length",
                                "option": "count_everyone_else_s_lengths",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You come with a reputation from the sponsored swim. You score with great authority and three competitors thank you, tearfully.",
                    "failure": "You count the way you counted lengths that day, only worse, and the winner is announced twice.",
                },
            ],
        },
        {
            "label": "Take the free hoop home as a keepsake",
            "description": "Free is free.",
            "critical_success": "The hoop turns out to be signed by a world champion. You hang it in the hall and tell the story at every party.",
            "success": "A nice sturdy hoop for the shed. You use it twice and feel excellent about the second time.",
            "mild_success": "The hoop sits in the hall. You walk past it and think, one day.",
            "mild_failure": "It is too big for the luggage rack, so you ride home on the bus wearing it like a halo.",
            "failure": "A woman at the desk says the hoop was for the Hoop-Off only and wants it back. You hand it over.",
            "critical_failure": "The hoop sets off the leisure centre security gate. You are accused, loudly, of hoop theft.",
            "checks": {"social": 1},
            "effects": {"happiness": "+XS", "stress": "-XS"},
        },
    ],
}
