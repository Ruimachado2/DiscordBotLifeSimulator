# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   diy_spare_part_wakes [diy/spare_part_wakes.py]: load on a win (in 2 days), if its conditions hold
# --- End of story links ---

# The Bookcase With One Spare Part

EVENT = {
    "id": "diy_flatpack_bookcase",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Bookcase With One Spare Part",
    "description": "You've built a flat-pack bookcase called BJORNTVÅ. It's finished, it's standing, and there is one large and important-looking part left over.",
    "options": [
        {
            "label": "Take it apart and start again",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_spare_part_wakes",
                                "option": "fit_the_part_now",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Having once fitted a part in your pyjamas at three in the morning, you find this one easy.",
                },
            ],
            "description": "Do it properly.",
            "critical_success": "You rebuild it flawlessly, and there's now no spare part. The shop hears and offers you money to write better instructions.",
            "success": "The part goes in. The bookcase stops leaning.",
            "mild_success": "It goes in somewhere. Probably the right somewhere.",
            "mild_failure": "You now have two spare parts.",
            "failure": "A panel splits down the middle and you have to buy another.",
            "critical_failure": "You end up with a shed's worth of spare parts and no bookcase.",
            "key": "rebuild",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Load it with books anyway",
            "description": "What could one part do?",
            "critical_success": "It holds every book you own and hums contentedly. You'll never doubt yourself again.",
            "success": "It takes the weight. The part was clearly decorative.",
            "mild_success": "It holds, so long as nobody walks past heavily.",
            "mild_failure": "It slowly leans over and has to be propped up with a tin of beans.",
            "failure": "It collapses and takes your best mug with it.",
            "deadly": "Buried under an entire bookcase of encouraging self-help books",
            "critical_failure": "It collapses in the small hours, just as you're underneath admiring it. All nine volumes on getting organised arrive on your head at once.",
            "key": "load",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"flags": ["mood_smug", "diy_spare_part"]},
        },
        {
            "label": "Frame the spare part",
            "description": "Call it art.",
            "critical_success": "A gallery owner sees it and buys it on the spot for a startling sum.",
            "success": "It looks rather good on the wall.",
            "mild_success": "People ask what it is. You say 'it's about loss'.",
            "mild_failure": "The frame falls off the wall.",
            "failure": "A guest recognises the part and knows exactly what you've done.",
            "critical_failure": "The part turns out to have been holding the whole thing up.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
