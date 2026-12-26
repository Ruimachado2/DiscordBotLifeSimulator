# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_first_strike [street_war/war_first_strike.py]: stand_with_the_aliens (next day)
# Always books:
#   war_leak [street_war/war_leak.py]: any option (next day)
# --- End of story links ---

# The Street War, part three, alien side (after war_first_strike, "Stand with
# the aliens"): the aliens put you in charge of Earth relations. Leads to
# war_leak.

EVENT = {
    "id": "war_liaison",
    "title": "Earth Relations Officer",
    "description": (
        "The saucer has a little office on the ground floor with a plant, a kettle and a "
        "sign: 'OFFICE OF EARTH RELATIONS (PLEASE KNOCK TWICE)'. You've been given the "
        "desk. There is a lanyard, a stapler and a laminated card that says 'WHAT TO DO "
        "IF THE HUMANS ARE UPSET'. It has one instruction: 'Biscuits.'\n\n"
        "Znarf rubs his hands. 'The humans have put up a barricade,' he says. 'Made of "
        "flags. We don't know how to get past flags.'"
    ),
    "followup_only": True,
    "conditions": {"flags": ["war_side_aliens"]},
    "options": [
        {
            "label": "Translate at the parish council",
            "description": "You've never been to one, but you can read.",
            "critical_success": "You translate so well that the parish council applaud, and the minutes say 'carried unanimously'. For one night, everyone agrees.",
            "success": "You translate the aliens' request for 'a parking space'. The parish council grants it, grudgingly. The minutes say 'noted'.",
            "mild_success": "You translate most of it. The council hears 'we come in peace, and also we need a hedge'. That's about right.",
            "mild_failure": "You mistranslate 'planning permission' as 'surrender'. The council demands to see the surrender.",
            "failure": "You translate 'thank you' as 'we'll be taking the pub'. The parish council vote to fight.",
            "critical_failure": "You mistranslate 'good evening' as a declaration of war, in front of the vicar. The meeting is adjourned and the vicar has to sit down.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Sneak the swan back",
            "description": "It was a misunderstanding. The swan is still on the roof, and it's looking at you.",
            "critical_success": "You smuggle the swan back at dawn. Mr Pemberton finds it, cries and trims it into a heart. For a minute, there's peace on the street.",
            "success": "You put the swan back in the night. Mr Pemberton is moved, and suspicious.",
            "mild_success": "You return the swan, but it's gone a bit wonky in the beam. Mr Pemberton calls it 'abstract'. He seems to like it.",
            "mild_failure": "You return the wrong swan. It's another swan, from another hedge. Number 12 is furious.",
            "failure": "You're spotted with a topiary swan in your arms at half past four. The street thinks you stole it.",
            "critical_failure": "The swan has been trimmed in the night by an alien with strong opinions. It looks like Mr Pemberton, and he's seen it.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Teach the aliens how to queue",
            "description": "It's the most important rule on Earth.",
            "critical_success": "The aliens learn to queue, then invent a queue for queuing. The street sees it, and, a little reluctantly, admires it.",
            "success": "The aliens queue at the post office in a perfect line. The street sees it. It's a good start.",
            "mild_success": "The aliens queue, but in a spiral. It's a very nice spiral, but it's not a queue.",
            "mild_failure": "The aliens queue for a bus. It isn't a bus stop. They wait there for hours, politely, in a ring.",
            "failure": "The aliens learn to queue, and then to skip the queue. They learn from the street, and they learn quickly.",
            "critical_failure": "The aliens learn to tut. They tut at the entire street. It lasts for hours. It does not help.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Accept a gift of alien technology",
            "description": "Znarf has a box. The box is warm. It hums your favourite song.",
            "critical_success": "The box is a Universal Translator, Kettle and Dog Walker. You don't use it, but it's lovely to have.",
            "success": "The box makes you slightly cleverer, and the tea slightly better. A good deal.",
            "mild_success": "The box does something to your thoughts, and something to the kettle. Both are an improvement.",
            "mild_failure": "The box turns out to be a very advanced doorbell. It plays your favourite song, all night.",
            "failure": "The box starts to hum, then to sing, then to demand to be fed. The street can hear it.",
            "critical_failure": "The box sends a message to every other box in the galaxy: 'We have a new friend.' You've been tagged.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "-1"}},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
    ],
}
