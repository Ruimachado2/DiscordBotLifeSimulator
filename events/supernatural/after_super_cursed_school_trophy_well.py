# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_cursed_school_trophy [supernatural/cursed_school_trophy.py]: tell_a_teacher on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_cursed_school_trophy, when "tell_a_teacher" went well.

EVENT = {
    "id": "after_super_cursed_school_trophy_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_cursed_school_trophy",
        "option": "tell_a_teacher",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The One to Tell",
    "description": "Word has got round that you're the pupil who reported **the glowing netball cup**, and something was done about it. Now the caretaker has stopped you in the corridor, holding a recorder at arm's length.\n\nIt's playing itself. It only knows one tune, and only half of that.",
    "options": [
        {
            "label": "Take it to a teacher",
            "description": "It worked last time.",
            "critical_success": "The music teacher recognises the tune, finishes it on the piano and the recorder sighs into silence. You get a certificate.",
            "success": "It's locked in the music cupboard. You get a house point.",
            "mild_success": "The teacher takes it, sighs and gives you a look.",
            "mild_failure": "The teacher says you're bringing these on yourself.",
            "failure": "The teacher is late for lunch and hands it back.",
            "critical_failure": "It squeals all through a staff meeting and you're blamed for all of it.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Teach it the other half",
            "description": "Sit down and practise together.",
            "critical_success": "The two of you play it through to the end. It's lovely, and you find you're rather musical.",
            "success": "It picks it up slowly and stops bothering people.",
            "mild_success": "It gets three more notes.",
            "mild_failure": "It disagrees with your version.",
            "failure": "You now can't get the tune out of your head.",
            "critical_failure": "It teaches you, and you whistle half a tune in every lesson without meaning to.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Start a service",
            "description": "Odd objects dealt with, small fee.",
            "critical_success": "Business booms. You solve a haunted ruler and a sulking globe, and your pockets are full of coins.",
            "success": "A few satisfied customers and some loose change.",
            "mild_success": "Your first client pays in crisps and one coin.",
            "mild_failure": "Nothing odd turns up all week except you, waiting.",
            "failure": "The deputy head shuts you down.",
            "critical_failure": "The recorder gets into your bag, plays all the way through assembly, and you have to give back every penny.",
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
