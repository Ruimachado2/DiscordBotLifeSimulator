# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_witness_signature [bureaucracy/witness_signature.py]: ask_the_soup_van_woman on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows admin_witness_signature, when "ask_the_soup_van_woman" went badly.

EVENT = {
    "id": "after_admin_witness_signature_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_witness_signature",
        "option": "ask_the_soup_van_woman",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Still Unwitnessed",
    "description": "The soup van plan did not get your form properly signed. The soup van woman feels bad that you're still without a witness, and says she **'knows people'**.",
    "options": [
        {
            "label": "Meet her people",
            "description": "They queue on Mondays",
            "critical_success": "Her queue includes a judge who likes minestrone. Signed, sealed and admired.",
            "success": "A retired vet signs between spoonfuls. Done.",
            "mild_success": "A man signs, but only after telling you about his knees.",
            "mild_failure": "Her people are mostly a man called 'Probably a Doctor'.",
            "failure": "Everyone she knows is related to her.",
            "critical_failure": "A customer signs as the King of Soup and the office opens a file on you.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Work a shift on the van",
            "description": "Become respectable together",
            "critical_success": "You serve so well that she pays you, signs as 'catering director' and the office is very impressed.",
            "success": "A warm afternoon, a few coins and a signature that passes.",
            "mild_success": "The signature's fine. You smell of leek.",
            "mild_failure": "You burn the lentil.",
            "failure": "You give out all the bread and she's too cross to find her pen.",
            "critical_failure": "You leave the handbrake off and pay for the dent.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ask the doormat man",
            "description": "Selling silly things is a real job",
            "critical_success": "It turns out he has three degrees and a seat on the local business council. He signs with a big swirl.",
            "success": "He signs, and the office takes it. Who knew?",
            "mild_success": "He signs, and throws in a doormat that says GO AWAY.",
            "mild_failure": "He signs with a little paw print stamp.",
            "failure": "He'll only sign if you buy the whole box of doormats.",
            "critical_failure": "He signs across every line and you have to start the form again.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
