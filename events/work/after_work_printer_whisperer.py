# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_printer_whisperer [work/printer_whisperer.py]: email_the_report_to_the_caf_down_the_road on a win (in 2 to 8 days)
# --- End of story links ---

# Follows work_printer_whisperer, when "email_the_report_to_the_caf_down_the_road" went well.

EVENT = {
    "id": "after_work_printer_whisperer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_printer_whisperer",
        "option": "email_the_report_to_the_caf_down_the_road",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Café Has Read It",
    "description": "**The café that printed your forty-page report** ran off a spare copy and left it by the sugar. Regulars are hooked. The owner asks when there'll be a sequel.",
    "options": [
        {
            "label": "Write part two",
            "description": "Give the people what they want.",
            "critical_success": "It's a sensation. The café sells tickets to your reading and you take the door money.",
            "success": "Your readers adore it and buy you lunch.",
            "mild_success": "Three people like it very much.",
            "mild_failure": "They say it's not as good as the first.",
            "failure": "You run out of ideas at page two.",
            "critical_failure": "Your characters are recognised by the real people, who are in the café.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Give a reading",
            "description": "Stand by the cake counter.",
            "critical_success": "Grown men sob at the section on staplers. A flapjack is named in your honour.",
            "success": "A warm round of applause over the coffee machine.",
            "mild_success": "The milk frother drowns the best bit.",
            "mild_failure": "A man falls asleep in his scone.",
            "failure": "You drop the pages in a latte.",
            "critical_failure": "They heckle, throw sugar lumps and demand the printer read it instead.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Take it back quietly",
            "description": "It was never meant to be fiction.",
            "critical_success": "The owner swaps it for a month of free coffee.",
            "success": "You get it back, with a brownie.",
            "mild_success": "You get back thirty-nine pages.",
            "mild_failure": "They've annotated it.",
            "failure": "One regular refuses to hand over chapter three.",
            "critical_failure": "It's been turned into the menu, and someone has ordered your appendix.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
