# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_fire_drill [work/fire_drill.py]: rescue_the_office_plant on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_fire_drill, when "rescue_the_office_plant" went badly.

EVENT = {
    "id": "after_work_fire_drill",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_fire_drill",
        "option": "rescue_the_office_plant",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Plant Awareness Training",
    "description": "After **your heroic plant rescue went wrong**, a course has been arranged in your honour. An envelope from Facilities invites you to a Saturday session: 'Leave It: Plants in an Emergency'.",
    "options": [
        {
            "label": "Go and take notes",
            "description": "Learn to walk away from a fern.",
            "critical_success": "You pass with such distinction that they pay you to speak at the next one.",
            "success": "You walk past six ferns without stopping once.",
            "mild_success": "You pass, though you glance back at a spider plant.",
            "mild_failure": "You fail the written part on cacti.",
            "failure": "You rescue the demonstration plant.",
            "critical_failure": "You rescue the instructor's bonsai, snap it and get the bill.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Argue for the plants",
            "description": "Somebody must speak for them.",
            "critical_success": "Your speech has the room in tears, and they start a collection for your Plant Brigade.",
            "success": "They agree to a plant evacuation rota.",
            "mild_success": "One man nods.",
            "mild_failure": "They ask you to sit down.",
            "failure": "You're made to apologise to the fire extinguisher.",
            "critical_failure": "Your demonstration sets off the real alarm and the whole course stands in the rain, looking at you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send a cactus instead",
            "description": "It can attend for you.",
            "critical_success": "It gets a certificate, which is framed, and a prize hamper that's yours by right.",
            "success": "The cactus is marked present.",
            "mild_success": "The cactus passes. You don't.",
            "mild_failure": "The cactus is turned away at the door.",
            "failure": "The cactus is posted back, angrily, and you sit on it.",
            "critical_failure": "The cactus is somehow promoted, and you're sent on the course twice.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
