# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_scientist_duplicator [cast/after_cast_scientist_duplicator.py]: share_the_chores on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The crazy scientist's duplicator makes a second one of the character.

EVENT = {
    "id": "cast_scientist_duplicator",
    "title": "There Are Two of You",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2,
    "once": True,
    "conditions": {"cast": {"scientist": "met"}},
    "description": "You borrowed {scientist}'s 'photocopier'. It wasn't a photocopier.\n\nThere is now a second you in the kitchen, eating your cereal and looking every bit as surprised as you are.",
    "options": [
        {
            "label": "Share the chores",
            "description": "Twice the hands.",
            "critical_success": "You two get a month of jobs done in a day, then your double bows and fizzles away happy. The house has never looked so good.",
            "success": "You split the chores and both finish by lunch. By teatime the copy has faded.",
            "mild_success": "Your double does half the washing up, the easy half, then vanishes.",
            "mild_failure": "Neither of you wants to do the bathroom. Nothing gets done.",
            "failure": "Your double makes a tremendous mess and fades before clearing it up.",
            "critical_failure": "Your double invites everyone you know round, then vanishes mid-party.",
            "checks": {"social": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Have a proper talk with yourself",
            "description": "Who better to ask?",
            "critical_success": "You tell each other the truth, gently. Something heavy lifts and stays lifted.",
            "success": "It turns out you're good company. You both feel much better.",
            "mild_success": "You agree about most things, especially biscuits.",
            "mild_failure": "You keep saying the same thing at the same time.",
            "failure": "Your double has opinions about your life choices. So many opinions.",
            "critical_failure": "You argue until dawn about who is the real one, and you're not sure you won.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"gloom": "-3"},
        },
        {
            "label": "March your double back to the scientist",
            "description": "Returns are accepted within one day.",
            "critical_success": "{scientist} is so delighted to get the sample back that they pay you handsomely from the biscuit tin.",
            "success": "{scientist} thanks you, reverses the machine and gives you something for your trouble.",
            "mild_success": "The double goes back in. {scientist} gives you a coin and your cereal bowl.",
            "mild_failure": "{scientist} presses the wrong button. Briefly, there are three of you.",
            "failure": "Your double runs for it. You chase yourself round the streets all day.",
            "critical_failure": "{scientist} sends the wrong one back. You spend the day proving you're you.",
            "checks": {"fitness": 1},
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"scientist": "+1"}},
            "failure_sets": {"cast": {"scientist": "-1"}},
        },
    ],
}
