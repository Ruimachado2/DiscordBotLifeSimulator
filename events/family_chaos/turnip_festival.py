# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_mum_viral [family_chaos/mum_viral.py]: become_mum_s_manager on high failure or mild success or high success or extreme success (in 5 to 12 days)
# --- End of story links ---

# Follows managing Mum after she went viral.

EVENT = {
    "id": "family_turnip_festival",
    "stages": ["teen", "young_adult"],
    "once": True,
    "title": "The Turnip Festival",
    "description": "The county Turnip Festival wants your mum as its star act, and the paperwork has your name on it as her manager.\n\nThere is a stage made of pallets, a man dressed as a turnip and a crowd that already knows the move.",
    "after": [
        {
            "event": "family_mum_viral",
            "option": "become_mum_s_manager",
            "outcome": "win",
            "in_days": [5, 12],
        },
        {
            "event": "family_mum_viral",
            "option": "become_mum_s_manager",
            "outcome": "failure",
            "in_days": [5, 12],
        },
    ],
    "options": [
        {
            "label": "Negotiate her a better deal",
            "description": "Talk turnips.",
            "critical_success": "You get Mum a fee, a trailer and a lifetime supply of swede you can sell on. She announces on stage that you're her favourite.",
            "success": "You get a fair fee and a parking space. Very professional.",
            "mild_success": "You get a fee, paid partly in turnips.",
            "mild_failure": "The organiser says you're 'a bit young for this' and offers you a sticker.",
            "failure": "You ask for too much and they book a dancing dog instead.",
            "critical_failure": "You sign away her dancing for another ten festivals. She reads the small print aloud at tea, slowly.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "social": "+S"},
        },
        {
            "label": "Dance with her",
            "description": "Back her up properly.",
            "critical_success": "The two of you make the whole tent go wild. A clip goes round the world, and this time you've got trousers on.",
            "success": "You do the turnip move side by side. It's the nicest thing you've done together in ages.",
            "mild_success": "You're half a beat behind all the way through, and she loves it.",
            "mild_failure": "You knock over the man in the turnip costume. He cannot get up.",
            "failure": "You freeze in front of everyone while Mum dances round and round you.",
            "critical_failure": "The pallets give way mid-move. The clip is called 'turnip mum falls with child'.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Let her retire at the top",
            "description": "One last dance, then out.",
            "critical_success": "Mum announces her retirement to tears and applause, then thanks you for looking after her. You both mean it.",
            "success": "She agrees, does a farewell spin and comes home for tea.",
            "mild_success": "She retires, apart from weddings.",
            "mild_failure": "She retires, then un-retires by the car park.",
            "failure": "She accuses you of holding her back and hires the man in the turnip costume.",
            "critical_failure": "She retires on stage, blames you by name, and forty people in turnip hats boo.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+XS"},
        },
    ],
}
