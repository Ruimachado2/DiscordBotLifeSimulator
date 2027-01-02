# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_loft_box_reg [home_life/loft_box_reg.py]: put_it_back_and_respect_its_wishes (in 10 to 20 days)
# --- End of story links ---

# The box marked REG, some weeks after it was put back in the loft.

EVENT = {
    "id": "home_reg_now",
    "title": "NOW",
    "stages": [
        "adult",
        "senior",
    ],
    "after": {
        "event": "home_loft_box_reg",
        "option": "put_it_back_and_respect_its_wishes",
        "in_days": [
            10,
            20,
        ],
    },
    "description": "You go up into the loft for a suitcase. The box marked 'REG' is back in its old place, except that 'NOT YET' has been crossed out. Underneath, in fresh thick marker, it now says 'NOW'.",
    "options": [
        {
            "label": "Open it, as instructed",
            "description": "It did say now.",
            "critical_failure": "It was a surprise party for Reg. Forty party poppers go off in your face and one takes the loft window with it.",
            "failure": "Inside is another box marked 'NOT YET'. You feel personally let down.",
            "mild_failure": "Inside is a cardigan, Reg's size. It is not yours. It itches anyway.",
            "mild_success": "Inside is a thank-you card: 'For waiting. Reg.' That's all. It's oddly nice.",
            "success": "Inside are Reg's life savings in a tobacco tin, with a note: 'For whoever could wait.'",
            "critical_success": "Inside is a tin of money, a perfect wristwatch and a photo of a man waving. He looks very pleased with you.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "money_lost": {"critical_failure": "-S"},
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Tell it you're not ready",
            "description": "It waited this long.",
            "critical_failure": "The box ticks all night, sulking, and you lie under it wide awake until the milk arrives.",
            "failure": "The box does not accept this. It's on the landing by morning.",
            "mild_failure": "The box ticks once, as if it is unhappy with you, and lets it go for now.",
            "mild_success": "The word fades back to 'SOON'. You can live with 'SOON'.",
            "success": "The box goes quiet and warm again. It seems to respect a person who can say no.",
            "critical_success": "A box of very good chocolates is waiting on the hatch next morning, labelled 'FAIR ENOUGH. REG.'",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Carry it down and open it over tea",
            "description": "Do it properly.",
            "critical_failure": "You drop it on the stairs. Something inside says 'oi', and then nothing ever again.",
            "critical_failure_effects": {"happiness": -35},
            "failure": "The lid sticks, the tea spills and you both end up on the carpet.",
            "mild_failure": "You open it and find sixty years of someone else's receipts. You read them all.",
            "mild_success": "A wind-up gramophone and one record. The song is called 'Reg's Waltz'. It's all right.",
            "success": "Old photos of your street, with a cheerful man in every one. You spend a lovely evening with them.",
            "critical_success": "The last photo is of your own front door, dated next week, with Reg giving a thumbs-up. You feel oddly looked after.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
    "once": True,
}
