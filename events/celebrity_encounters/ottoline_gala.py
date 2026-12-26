# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_opera_diva_high_note [celebrity_encounters/opera_diva_high_note.py]: sing_the_duet on a win (in 5 to 14 days)
# --- End of story links ---

EVENT = {
    "id": "celeb_ottoline_gala",
    "title": "Darling Thunder, You're On",
    "description": "A card arrives, scented and very large. 'DARLING THUNDER,' it says. Madame Ottoline has not forgotten the duet by the frozen peas. Her partner for the Grand Gala has lost his voice, and she will accept nobody else from the whole of the supermarket.",
    "stages": ["adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "celeb_opera_diva_high_note",
        "option": "sing_the_duet",
        "in_days": [5, 14],
        "outcome": "win",
    },
    "options": [
        {
            "label": "Sing at the Gala",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+L", "money": "+S", "stress": "+XS"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
            "critical_failure": "Your top note puts out every candle and one chandelier. The Gala ends in the dark.",
            "failure": "Without the frozen peas behind you, nothing comes out but a squeak.",
            "mild_failure": "You come in a bar early and stay there, a bar ahead, all night.",
            "mild_success": "You get through it in your own key. Ottoline sings round you, kindly.",
            "success": "You hold the note for nine seconds, just as you did in aisle seven. The house rises to its feet.",
            "critical_success": "The roof lifts a clear inch. Ottoline weeps, gives you her bouquet and calls you her equal, once, quietly.",
        },
        {
            "label": "Ask to do it in the supermarket instead",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "The manager bans you both. The ban is delivered in a very good baritone.",
            "failure": "Ottoline takes it as an insult to her art and sings about you at the bus stop.",
            "mild_failure": "The tannoy keeps interrupting your finale with offers on mince.",
            "mild_success": "A small audience of shoppers claps between errands. Ottoline says it has 'honesty'.",
            "success": "The whole of aisle seven joins in. It is the best-reviewed performance of her year.",
            "critical_success": "Every branch in the county wants you. Ottoline has never been so happy next to pickled onions.",
        },
        {
            "label": "Turn pages for the pianist",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "You turn two pages at once and the pianist plays the wrong opera for some minutes.",
            "failure": "The music slides off the stand. You crawl after it during the quiet bit.",
            "mild_failure": "You sneeze on the soft note. Ottoline's eyes find you at once.",
            "mild_success": "You get most of the pages right and watch the show from the best seat in the house.",
            "success": "Every page on time. Ottoline nods to you at the curtain call.",
            "critical_success": "The pianist says you're the finest page-turner of a generation and means it.",
        },
        {
            "label": "Send your apologies and some onions",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "The onions arrive during rehearsal and she explodes the orchestra's water glasses.",
            "failure": "She returns the onions, pointedly, one at a time.",
            "mild_failure": "A reply arrives that just says 'Coward' in gold ink.",
            "mild_success": "She keeps the onions and forgives you, mostly.",
            "success": "A signed programme arrives: 'For my thunder, next year.'",
            "critical_success": "She dedicates the aria to you and the onions. You listen on the radio in your slippers.",
        },
    ],
}
