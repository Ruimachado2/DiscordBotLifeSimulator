# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_inlaw_parrot [relationships/inlaw_parrot.py]: any option (in 7 to 14 days)
# --- End of story links ---

# Follows minding the mother-in-law's parrot.

EVENT = {
    "id": "rel_admiral_goes_home",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "The Cruise Is Over",
    "description": "{partner}'s mum is back from her cruise, very brown from the sun, to collect Admiral Pickles.\n\nThe Admiral has been with you long enough to learn things. He clears his throat on the doorstep.",
    "conditions": {"partner": "married"},
    "after": {"event": "rel_inlaw_parrot", "in_days": [7, 14]},
    "options": [
        {
            "label": "Let him say whatever he likes",
            "description": "You have nothing to hide. Probably.",
            "critical_success": "The Admiral sings your praises for five whole minutes. Your mother-in-law is so astonished that she hugs you.",
            "success": "He says something nice. She looks at you differently all through tea.",
            "mild_success": "He mostly talks about the post. You get away with it.",
            "mild_failure": "He repeats what you said about her hat.",
            "failure": "He does your impression of her, and it's very good.",
            "critical_failure": "He does your impression of her, then {partner}'s, then shares something from the bathroom. Nobody stays for tea.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rel_inlaw_parrot",
                                "option": "teach_him_nice_things_to_say",
                                "outcome": "win",
                            }
                        ]
                    },
                    "critical_success": "'Well done, dear,' says the Admiral, in your voice. 'Lovely.' Your mother-in-law has to borrow a tissue.",
                    "success": "The Admiral says 'lovely' and 'well done, dear', just as you taught him. You can see her heart melting.",
                }
            ],
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Offer to keep him",
            "description": "He's grown on you.",
            "critical_success": "She says he's clearly happier here, and that you must be a kind person after all. He stays for weekends and she brings cake.",
            "success": "She's touched, says no, and lets you visit.",
            "mild_success": "She says no, though she seems pleased you asked.",
            "mild_failure": "The Admiral says 'good riddance' at exactly the wrong moment.",
            "failure": "She takes it to mean you think she neglects him.",
            "critical_failure": "The Admiral bites you as you hold him out. He has made his choice.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Have the cage packed by the door",
            "description": "Quick handover, no chat.",
            "critical_success": "The handover takes ninety seconds, a new record, and you have the house to yourselves with a bottle of something from the cruise.",
            "success": "She takes the bird and leaves a stick of rock. Silence at last.",
            "mild_success": "She stays for one very long tea.",
            "mild_failure": "She notices you packed his things early and mentions it twice.",
            "failure": "The cage door was open. You spend the afternoon on the roof.",
            "critical_failure": "The Admiral refuses to go and barricades himself in your wardrobe for a week.",
            "effects": {"stress": "-M"},
        },
    ],
}
