# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_out_of_cyan [gadgets/out_of_cyan.py]: copy_it_out_by_hand on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows tech_out_of_cyan, when "copy_it_out_by_hand" went badly.

EVENT = {
    "id": "after_tech_out_of_cyan_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_out_of_cyan",
        "option": "copy_it_out_by_hand",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Library Printer",
    "description": "Copying that page out by hand got you nowhere, and you still need it. The library has a printer, a queue and a sign that reads **'She is having one of her days'**.",
    "options": [
        {
            "label": "Charm the printer",
            "description": "Compliment her paper tray.",
            "critical_success": "She prints your page in full colour, for nothing, and adds a little border.",
            "success": "One crisp page. You thank her warmly.",
            "mild_success": "It comes out slightly pink, but readable.",
            "mild_failure": "She prints half and needs a rest.",
            "failure": "She prints somebody else's recipe at you.",
            "critical_failure": "She swallows your coins and your page and then plays dead.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-XS"},
            "standing": {
                "critical_success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Feed her cyan",
            "description": "Buy a cartridge as a peace offering.",
            "critical_success": "She's so moved that she prints your page and pays you back out of the coin slot.",
            "success": "The page slides out at once.",
            "mild_success": "It works, after three tries at the flap.",
            "mild_failure": "It's the wrong cartridge.",
            "failure": "You get blue on everything.",
            "critical_failure": "The cartridge bursts over the returns desk and you pay for both.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "standing": {"critical_success": {"appliances": "+1"}, "success": {"appliances": "+1"}},
        },
        {
            "label": "Ask a librarian",
            "description": "Whisper your plight.",
            "critical_success": "The librarian simply takes your page into a back room and brings it back covered in shiny plastic, with a wink.",
            "success": "Sorted in a minute, quietly.",
            "mild_success": "Sorted, after a long form.",
            "mild_failure": "You're shushed for explaining.",
            "failure": "You're told to book for next week.",
            "critical_failure": "Your library card turns up an old charge and you pay it to get out.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
