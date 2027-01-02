# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_stuck_tractor_beam [alien_abduction/stuck_tractor_beam.py]: shout_up_some_troubleshooting_tips on a loss (in 2 to 8 days)
# May book:
#   then_alien_stuck_tractor_beam [alien_abduction/then_alien_stuck_tractor_beam.py]: work_through_the_manual on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows alien_stuck_tractor_beam, when "shout_up_some_troubleshooting_tips" went badly.

EVENT = {
    "id": "after_alien_stuck_tractor_beam",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_stuck_tractor_beam",
        "option": "shout_up_some_troubleshooting_tips",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Technical Support",
    "description": "Your **shouted troubleshooting tips to the jammed saucer** did not do the trick first time. Now a tiny phone has been lowered on a string, and you appear to be their helpline.",
    "options": [
        {
            "label": "Work through the manual",
            "description": "Page by page, in your dressing gown",
            "critical_success": "On page three you find the 'unjam' button. They're so grateful they send down a gift and leave the garden neater than before.",
            "success": "You sort it out, calmly and correctly, and the phone is reeled back up.",
            "mild_success": "You fix most of it. A small glow remains over the compost.",
            "mild_failure": "The manual is in circles. So are the gnomes.",
            "failure": "You press the wrong thing and your wheelie bin goes up.",
            "critical_failure": "You switch on 'full power' and lose the roof of the shed.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Put them on hold",
            "description": "See how they like it",
            "critical_success": "They like the music you play while they wait so much that they stay calm, and the fault fixes itself. They ask for the tune.",
            "success": "While they wait, somebody up there finds the fuse.",
            "mild_success": "They wait patiently and ring back at tea.",
            "mild_failure": "They put you on hold while you're holding them.",
            "failure": "The voice comes down in person to complain.",
            "critical_failure": "They rate your service one star and beam up your doormat.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Say it's someone else's job",
            "key": "say_it_s_a_different_department",
            "description": "The oldest trick there is",
            "critical_success": "They thank you, ring somebody useful and have it mended within the minute.",
            "success": "The voice says 'quite understand' and pulls up the phone.",
            "mild_success": "They go away, then ring back to ask for the number.",
            "mild_failure": "They transfer your call back to you and it goes round and round.",
            "failure": "The voice can tell, and sounds very hurt.",
            "critical_failure": "The 'someone else' is the space complaints office, and they've opened a file on you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
