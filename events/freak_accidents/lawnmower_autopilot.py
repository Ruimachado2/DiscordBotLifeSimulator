# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_lawnmower_autopilot [freak_accidents/after_freak_lawnmower_autopilot.py]: stand_on_a_garden_chair on a loss (in 2 to 8 days)
#   after_freak_lawnmower_autopilot_well [freak_accidents/after_freak_lawnmower_autopilot_well.py]: stand_on_a_garden_chair on a win (in 2 to 8 days)
# --- End of story links ---

# The robot lawnmower has decided the whole street is lawn.

EVENT = {
    "id": "freak_lawnmower_autopilot",
    "title": "The Lawnmower Has Ambitions",
    "description": (
        "Somebody's robot lawnmower has finished their garden, then the next one, then the "
        "verge, and it's now mowing the pavement in neat stripes. It's very thorough. It has "
        "spotted {name}'s ankles, which it seems to think are a sort of tall grass.\n\n"
        "It reverses, flashes its little light, and charges."
    ),
    "options": [
        {
            "label": "Flip it over",
            "description": "Get your fingers under it and turn it on its back like a tortoise.",
            "critical_success": "You flip it in one go. Its wheels spin uselessly. The whole street brings you biscuits.",
            "success": "You flip it and it gives up with a sad beep. You've saved everyone's ankles.",
            "mild_success": "You flip it on the second go, with a nick on your thumb to show for it.",
            "mild_failure": "It dodges, circles and gives your trainers a very short trim.",
            "failure": "It gets your shoelace and drags you across three lawns.",
            "critical_failure": "You reach underneath it. That's the end with the blades.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Mown down by a robot lawnmower that took its job too seriously",
            "sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Lure it into the pond",
            "description": "Lead it on a chase. It can't swim. Probably.",
            "critical_success": "It follows you right into the pond and sinks with a dignified fizz. A duck salutes.",
            "success": "It chases you round the garden and plops into the pond. Done.",
            "mild_success": "It goes in the pond, and so do you, but you can climb out.",
            "mild_failure": "It stops at the edge. You don't.",
            "failure": "It chases you into the greenhouse. It's a mess.",
            "critical_failure": "It can swim.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Chased into a pond by a lawnmower",
        },
        {
            "label": "Stand on a garden chair",
            "description": "It only cuts what's at ground level.",
            "critical_success": "It circles your chair until its battery dies. You step down a winner and the owner pays you for the trouble.",
            "success": "You wait on the chair until its battery runs out. Boring, but safe.",
            "mild_success": "It gives up after an hour. Your legs are stiff from balancing.",
            "mild_failure": "It mows one leg of the chair and you topple off.",
            "failure": "It mows two legs of the chair.",
            "critical_failure": "It calls for backup. A strimmer arrives.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M"},
            "money_lost": {"failure": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Find the owner",
            "description": "Someone has an app for this.",
            "critical_success": "The owner switches it off and is so embarrassed they give you a crate of homegrown tomatoes.",
            "success": "You knock on doors until you find the owner. One tap and it's asleep.",
            "mild_success": "You find the owner. They can't find their phone. Eventually they do.",
            "mild_failure": "The owner is on holiday. You're on your own.",
            "failure": "The owner denies all knowledge and calls you a busybody.",
            "critical_failure": "The owner blames you for 'confusing it'.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "sport_lawnmower_derby"}]},
                    "success": "You recognise the flames painted on its side and go straight to Doris's owner. One tap and it's asleep.",
                    "failure": "You tell the owner it drives like Doris. It was the wrong thing to say, and you're called a busybody.",
                },
            ],
        },
    ],
}
