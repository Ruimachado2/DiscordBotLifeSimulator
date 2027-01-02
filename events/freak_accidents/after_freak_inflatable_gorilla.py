# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_inflatable_gorilla [freak_accidents/inflatable_gorilla.py]: grab_the_nearest_railing_and_shout on a win (in 2 to 8 days)
# May book:
#   then_freak_inflatable_gorilla [freak_accidents/then_freak_inflatable_gorilla.py]: check_the_ropes_first on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_inflatable_gorilla, when "grab_the_nearest_railing_and_shout" went well.

EVENT = {
    "id": "after_freak_inflatable_gorilla",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_inflatable_gorilla",
        "option": "grab_the_nearest_railing_and_shout",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Gorilla Relaunch",
    "description": "You held on, shouted and got free of the **giant purple gorilla**. The car showroom is reinflating it on Saturday and would like its most famous passenger to cut the ribbon.",
    "options": [
        {
            "label": "Cut the ribbon",
            "description": "Face your foe.",
            "critical_success": "The crowd roars, the gorilla stays put and the showroom gives you a generous envelope.",
            "success": "A smart snip, some applause and a free hot dog.",
            "mild_success": "The scissors are blunt, but you get there.",
            "mild_failure": "You make a speech to a queue for hot dogs.",
            "failure": "The gorilla leans over and sits on you gently.",
            "critical_failure": "You cut one of the ropes that holds it down instead of the ribbon and are sent the bill.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Check the ropes first",
            "description": "Trust nothing purple.",
            "critical_success": "You spot a frayed knot just in time. You are a hero twice.",
            "success": "Your knots hold. The gorilla behaves beautifully.",
            "mild_success": "You retie one rope and feel better.",
            "mild_failure": "They ask you to stop fiddling.",
            "failure": "You tie yourself to the gorilla again, briefly.",
            "critical_failure": "You untie the last rope that was holding it, and it sets off for the main road.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Send your regards",
            "description": "Stay well clear.",
            "critical_success": "You watch from a bench with a cold drink. It is the best view there is.",
            "success": "A quiet Saturday, well away from apes.",
            "mild_success": "You see its purple head over the rooftops and shudder.",
            "mild_failure": "They send a photographer to you instead.",
            "failure": "They print 'too scared' under your picture.",
            "critical_failure": "The gorilla breaks free and drifts past your window, slowly, looking in.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
