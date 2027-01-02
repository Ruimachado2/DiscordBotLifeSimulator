# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_out_of_cyan [gadgets/after_tech_out_of_cyan.py]: copy_it_out_by_hand on a win (in 2 to 8 days)
#   after_tech_out_of_cyan_badly [gadgets/after_tech_out_of_cyan_badly.py]: copy_it_out_by_hand on a loss (in 2 to 8 days)
# --- End of story links ---

# Out of Cyan

EVENT = {
    "id": "tech_out_of_cyan",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Out of Blue Ink",
    "description": (
        "You only want one black and white page. The printer says it cannot go on without cyan (the blue ink), and then says, out loud, that rules are rules."
    ),
    "options": [
        {
            "label": "Buy the blue ink",
            "key": "buy_the_cyan",
            "description": "Give in to the machine.",
            "critical_success": "The printer is so touched that it prints your page, a spare and a small drawing of you.",
            "success": "One crisp page at last. The printer thanks you for shopping with it.",
            "mild_success": "You get your page, slightly blue.",
            "mild_failure": "Now it says it's low on magenta.",
            "failure": "It accepts the cyan, then declares it isn't genuine cyan.",
            "critical_failure": "The cartridge bursts. You are cyan to the elbows and so is the carpet, which needs replacing.",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"money": "-S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Reason with it",
            "description": "Explain that black is black.",
            "critical_success": "It sees your point, cries a little ink and agrees to print whatever you like, for ever, as long as you visit.",
            "success": "After a frank talk it lets this one through. Just this once, it says.",
            "mild_success": "It prints the top half of your page to be nice.",
            "mild_failure": "It asks you to put your request in writing, which would need printing.",
            "failure": "It quotes its own manual at you for an hour.",
            "critical_failure": "It reports you to the other appliances, and the kettle won't boil for you now.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+S", "social": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Copy it out by hand",
            "description": "Humans managed for centuries.",
            "critical_success": "Your handwriting is so lovely that people ask to keep the page. The printer sulks.",
            "success": "Ten minutes' work and you're done. The printer pretends not to care.",
            "mild_success": "Legible, mostly. One word had to be crossed out.",
            "mild_failure": "You run out of page before you run out of words.",
            "failure": "Your hand cramps into a claw.",
            "critical_failure": "The printer reads each word aloud as you write it, wrongly, until you give up and lie down.",
            "difficulty": "easy",
            "effects": {"intelligence": "+XS"},
        },
    ],
}
