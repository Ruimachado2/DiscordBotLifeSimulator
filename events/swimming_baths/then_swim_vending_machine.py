# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_swim_vending_machine [swimming_baths/after_swim_vending_machine.py]: fix_the_machine_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_swim_vending_machine, when "fix_the_machine_yourself" went badly.

EVENT = {
    "id": "then_swim_vending_machine",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_swim_vending_machine",
        "option": "fix_the_machine_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Health and Safety",
    "description": "**Your attempt to mend the soup machine went badly.** The leisure centre has answered in the most serious way it can: a safety video, and they think you'd be perfect as the Person Who Gets It Wrong.",
    "options": [
        {
            "label": "Play the part",
            "description": "With feeling",
            "critical_success": "Your performance is so good that other leisure centres buy the video, and you get a fee.",
            "success": "One take. The crew applaud.",
            "mild_success": "Good, though you keep doing it right by accident.",
            "mild_failure": "You're asked to look more foolish and you were trying to look clever.",
            "failure": "The soup is real and lukewarm and yours.",
            "critical_failure": "You demonstrate the wrong way so well that the machine goes off again, over the director.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Play the hero instead",
            "description": "Rewrite the script",
            "critical_success": "They love your version, film it at once and the town decides you're a safety champion.",
            "success": "You get one noble line: 'Fetch a grown-up.'",
            "mild_success": "You're the hero's friend, seen from behind.",
            "mild_failure": "The director says heroes don't have broth in their hair.",
            "failure": "You're cast as the wet floor sign.",
            "critical_failure": "Your rewrite is so long that they use the first draft, with your face slowed down.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Politely refuse",
            "description": "You've suffered enough",
            "critical_success": "They understand completely, stop making a fuss and give you a month of free swims.",
            "success": "They use a cardboard cut-out. Fine.",
            "mild_success": "They use a cut-out of you.",
            "mild_failure": "They use the security camera footage.",
            "failure": "The manager says it's a shame you don't care about safety.",
            "critical_failure": "The video goes ahead with an actor who does your walk.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
