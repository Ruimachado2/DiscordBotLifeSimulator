# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_borrowed_speech [weddings/borrowed_speech.py]: read_it_anyway on a big win (in 3 days)
# --- End of story links ---

# Word Gets Round

EVENT = {
    "id": "wed_speaker_for_hire",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Word Gets Round",
    "description": "Your wedding speech has been talked about. A couple you have never met would like you to do theirs, and the reception starts in an hour.",
    "after": {
        "event": "wed_borrowed_speech",
        "option": "read_it_anyway",
        "outcome": "big_win",
        "in_days": 3,
    },
    "options": [
        {
            "label": "Charge a fee",
            "description": "Talent isn't free.",
            "critical_success": "They pay double and book you for their cousin too.",
            "success": "The speech is a hit and they pay up happily, with a slice of cake on top.",
            "mild_success": "They pay half, because they say only half the jokes were funny.",
            "mild_failure": "They haggle you down to a bread roll. You accept, somehow.",
            "failure": "They keep your notes and give you nothing.",
            "critical_failure": "You toast the wrong couple in the wrong room, and are made to buy them all drinks.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Do it for the cake",
            "description": "Three tiers, one slice each.",
            "critical_success": "You are given an entire tier to yourself. It is the best one.",
            "success": "A lovely speech and a very large slice.",
            "mild_success": "A fair speech and a fair slice, mostly icing.",
            "mild_failure": "The cake is fruit cake. You do not care for fruit cake.",
            "failure": "The speech flops and your slice goes to the dog under table six.",
            "critical_failure": "You lean on the cake for emphasis. It was not built for emphasis.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Retire at the top",
            "description": "Stop while you're winning.",
            "critical_success": "Your silence becomes legendary. People speak of the speech for years.",
            "success": "You decline with grace and enjoy a quiet afternoon.",
            "mild_success": "You decline, then spend an hour wondering what you'd have said.",
            "mild_failure": "They ask again, and again, through the letterbox.",
            "failure": "They think you're too important for them now and tell everyone so.",
            "critical_failure": "They read out your refusal at the reception, in a silly voice.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
