# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_council_tax_band_review [bureaucracy/after_admin_council_tax_band_review.py]: pretend_nobody_is_home on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Council Tax Band Review

EVENT = {
    "id": "admin_council_tax_band_review",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"living": ["shared", "own_place"]},
    "title": "The Council Tax Band Review",
    "description": (
        "A man from the council arrives with a clipboard, a laser measure and a very flat expression. "
        "He says your home has been 'reassessed' and that he needs to check whether the hallway is, "
        "in his words, 'aspirational'.\n\n"
        "He has already measured your doormat twice and written something down both times."
    ),
    "options": [
        {
            "label": "Give him a tour",
            "description": "Be a good host. Mention the damp politely.",
            "critical_success": "He is so charmed by the tour that he moves you down two bands and leaves a pamphlet about discounts.",
            "success": "He drops you a band and says it is the nicest damp patch he has seen all year.",
            "mild_success": "He nods, writes a number and leaves. The number turns out to be fine.",
            "mild_failure": "He finds a loft conversion nobody remembers doing and sighs as if you had told him a lie.",
            "failure": "Your tour finds a conservatory you did not know you had. It is going on the bill.",
            "critical_failure": "He opens a cupboard, the ironing board falls on him, and a note is made about 'hazards that may be a feature'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Measure everything yourself",
            "description": "Arrive at the numbers before he does.",
            "critical_success": "Your measurements are so exact that he asks if you want a job. You decline, but it is flattering.",
            "success": "Your figures match his closely enough that he agrees to use yours, which are slightly smaller.",
            "mild_success": "You and he argue about the width of the landing for an hour and settle on a number nobody likes.",
            "mild_failure": "You measure in feet and he measures in metres. Neither of you will give way.",
            "failure": "Your tape measure snaps back and takes out a lamp. The council bills you for the 'lighting uplift'.",
            "critical_failure": "You discover your home is two feet larger than the paperwork says, and say so out loud, in front of him. He works out the back payment on the spot, and takes it.",
            "checks": {"intelligence": 1, "stress": 1},
            "effects": {"stress": "+S", "money": "-S"},
            "money_lost": {"critical_failure": -100},
        },
        {
            "label": "Offer him a biscuit",
            "description": "Tea has solved bigger things than this.",
            "critical_success": "He eats three biscuits, calls you a 'proper resident' and forgets to finish the form.",
            "success": "He stays for a cup of tea and, over the second biscuit, rounds everything down.",
            "mild_success": "He takes the biscuit but not the hint. It is still a pleasant ten minutes.",
            "mild_failure": "He declines the biscuit as a 'possible inducement' and writes that down.",
            "failure": "The biscuit is stale. He notes it in a section called 'condition of premises'.",
            "critical_failure": "He chokes slightly, you pat his back, and the council describes this as an 'incident'.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Pretend nobody is home",
            "conduct": "shifty",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_shower_noise_complaint"}]},
                    "success": "He knocks for a while and goes. Your neighbour, who reports your singing, fails to report you this once.",
                    "failure": "The man with the decibel meter tells him you're definitely in, because he can hear you breathing. This goes in the report.",
                }
            ],
            "description": "Lie on the sofa in silence.",
            "critical_success": "He leaves a card, gives up, and the review is quietly lost in a drawer for a year.",
            "success": "He knocks for a while and goes away. You enjoy a quiet afternoon on the carpet.",
            "mild_success": "He leaves a card and you are left with the faint feeling of being watched through the letterbox.",
            "mild_failure": "He knocks, calls through the letterbox and mentions your name, twice.",
            "failure": "He peers through the window and you make eye contact from the floor. This goes in the report.",
            "critical_failure": "He is still there at dusk, now with a second man holding a bigger clipboard.",
            "checks": {"stress": 1, "happiness": 1},
            "effects": {"stress": "-S", "happiness": "-S"},
        },
        {
            "label": "Show him your lanyard",
            "key": "member_show_your_lanyard",
            "description": "Colleague to colleague.",
            "critical_success": "He goes pale, apologises to a senior member of Room 4 and drops you two bands to be safe.",
            "success": "'Oh, you're one of us,' he says, and puts the measure away. Down a band.",
            "mild_success": "He knocks a little off, as long as you'll sign his leaving card.",
            "mild_failure": "He's from a rival floor. He measures everything twice.",
            "failure": "He reports you for pulling rank. The hallway is declared very aspirational.",
            "critical_failure": "Ms Hartigan is his aunt's bowls partner, and hears the whole thing by teatime. So does Payroll.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
                "money": "-S",
            },
        },
    ],
}
