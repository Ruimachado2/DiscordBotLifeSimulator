# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   manor_the_letter [haunted_manor/the_letter.py]: sell_it_unseen on a win (in 6 to 18 days)
# May book:
#   manor_clive_housewarming [haunted_manor/clive_housewarming.py]: go_and_help_him, teach_him_spoons_over_the_phone on a win (in 8 to 18 days)
# --- End of story links ---

# Clive, who bought Mallowmere unseen, has found the gravy boat problem.

EVENT = {
    "id": "manor_clive_calls",
    "title": "Clive Loves a Project",
    "description": "It's Clive, who bought Mallowmere Hall off you without seeing it. He sounds tired. 'Lovely place,' he says. 'Just a quick one. There's a see-through man in a tailcoat and he says I hold my spoon like a builder. Is that included?'",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "manor_the_letter",
        "option": "sell_it_unseen",
        "outcome": "win",
        "in_days": [6, 18],
    },
    "options": [
        {
            "label": "Go and help him",
            "conduct": "kind",
            "description": "You've never even seen the place.",
            "critical_success": "You and the butler, Spindle, get on at once. Clive is so relieved he pays you a consultancy fee you could live on for a while.",
            "success": "You help them make peace over tea. Clive pays for your time.",
            "mild_success": "Spindle agrees to stop mentioning spoons before noon.",
            "mild_failure": "Spindle starts to hate your shoes as well. Now he has two things to fix.",
            "failure": "Clive locks you in with the ghost and goes on holiday.",
            "critical_failure": "Spindle follows you home for the weekend, tutting.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
                "social": "+S",
            },
        },
        {
            "label": "Say the ghost is protected",
            "key": "say_it_s_a_listed_ghost",
            "description": "Old buildings can be protected. Why not ghosts?",
            "critical_success": "Clive is delighted: protected things get money from the government. He sends you a hamper.",
            "success": "Clive accepts this completely and hangs up happier.",
            "mild_success": "Clive says he'll check. He won't.",
            "mild_failure": "Clive asks for the certificate. You draw one. It's not your best.",
            "failure": "Clive rings his solicitor, who rings yours. You haven't got one.",
            "critical_failure": "Clive turns up on your doorstep with his suitcase. And the butler.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
                "intelligence": "+S",
            },
            "text_variants": [
                {
                    "conditions": {"flags": ["mus_volunteer"]},
                    "success": "You say it very seriously, like a museum guide. Clive accepts this completely and hangs up happier.",
                }
            ],
        },
        {
            "label": "Teach him spoons over the phone",
            "description": "How hard can it be?",
            "critical_success": "By the end of the call Clive has flawless table manners and a friend for eternity. So, somehow, do you.",
            "success": "Spindle, listening in, says 'adequate'. Clive cries.",
            "mild_success": "Clive improves slightly. The call lasts three hours.",
            "mild_failure": "You get the spoons wrong. Spindle takes the phone.",
            "failure": "You're now being corrected by a butler down a phone line.",
            "critical_failure": "Spindle declares you both hopeless and starts ringing you nightly.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
        },
        {
            "label": "Say the line's bad",
            "description": "Kshhh. Kshhh.",
            "critical_success": "Clive sorts it out himself and sends a postcard of the two of them doing the crossword.",
            "success": "You hang up. Clive never rings again. Lovely.",
            "mild_success": "He rings back twice, then gives up.",
            "mild_failure": "He texts you photographs of his spoon.",
            "failure": "He writes. At length. Weekly.",
            "critical_failure": "A tailcoated whisper comes down the dead line: 'Your crackle is very poor.'",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
