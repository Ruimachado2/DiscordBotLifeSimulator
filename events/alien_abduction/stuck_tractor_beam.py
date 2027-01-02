# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_alien_stuck_tractor_beam [alien_abduction/after_alien_stuck_tractor_beam.py]: shout_up_some_troubleshooting_tips on a loss (in 2 to 8 days)
#   after_alien_stuck_tractor_beam_well [alien_abduction/after_alien_stuck_tractor_beam_well.py]: shout_up_some_troubleshooting_tips on a win (in 2 to 8 days)
# --- End of story links ---

# A tractor beam gets stuck on over the garden

EVENT = {
    "id": "alien_stuck_tractor_beam",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 5,
    "title": "Beam Me Out of This Garden",
    "description": (
        "A pale beam of light has been shining on your back garden since breakfast. It has lifted the washing line, two gnomes and a very surprised hen. Everything is slowly spinning just above the ground.\n\nHigh above, a sorry voice says: 'Sorry, it's stuck. Have you tried turning it off and on again?'"
    ),
    "options": [
        {
            "label": "Stand in it and enjoy the float",
            "description": "It's weirdly relaxing.",
            "critical_success": "You float for an hour, completely calm. You come down with your back cured, your mind clear and a feeling that you finally understand ducks.",
            "success": "You drift gently for a while and come down feeling lighter than you have in years. The gnomes are jealous.",
            "mild_success": "It's pleasant for ten minutes. Then you realise you're spinning, and the gnomes are better at controlling it than you.",
            "mild_failure": "You float up nicely, then the beam flickers and drops you in the compost bin, still very relaxed.",
            "failure": "The beam sets you down on the hen's side of the garden. The hen has views about this and pecks you for ten minutes.",
            "critical_failure": "You float in the beam until you feel sick, then the beam flickers, stops and starts again, pointing the other way. It drops you at the nearest drop-off point, a service station the size of a small moon, where nobody speaks your language.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+XS"},
            "critical_failure_sets": {"place": "galactic_services"},
        },
        {
            "label": "Shout up some tips to fix it",
            "key": "shout_up_some_troubleshooting_tips",
            "description": "You've fixed the internet box before. How different can it be?",
            "critical_success": "Your advice works at once and the beam clicks off. The voice sends down a small gift basket and the washing line sets itself neatly back up.",
            "success": "After a few tries at 'have you tried the little button' the beam switches off. Your washing lands neatly in a flower bush.",
            "mild_success": "The beam goes off. Your washing comes down unevenly, one sock still missing, but nothing is broken.",
            "mild_failure": "You shout for twenty minutes. The voice says 'Right. Right. Yes. Mm.' then puts you on hold. Music plays out of the sky.",
            "failure": "Your advice makes the beam turn pink and drop the gnomes from some height. Both are fine, which is more than you can say for the lawn.",
            "critical_failure": "The beam reverses, pulls the hen up to the ship and returns her wearing a tiny hat. Everyone is calm about it, except the hen.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "social": "+XS"},
        },
        {
            "label": "Hang the rest of the washing in the beam",
            "description": "Free tumble dryer.",
            "critical_success": "The beam dries everything in minutes and presses it, folded, into a neat pile. Even your socks match. You take this as a sign.",
            "success": "Everything comes out dry, soft and with a faint strange smell. You save a lot on the energy bill this month.",
            "mild_success": "Most of it comes out dry. One shirt now glows slightly in the dark, but it's a nice glow.",
            "mild_failure": "Half the washing dries and half goes up out of sight. You never find out where. It's the better half.",
            "failure": "The beam dries your clothes so hard they're stiff as cardboard. Your jeans can now stand up on their own.",
            "critical_failure": "The whole lot vanishes into the sky. A single sock comes back that evening with a polite note and a burn mark.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Ring the council",
            "description": "There must be a form.",
            "critical_success": "A very quick officer arrives within the hour with a clipboard and a long stick, and the beam is gone. You are given a certificate and a bright safety vest.",
            "success": "The council says it's a health and safety matter and sends someone. They switch it off with a strict look.",
            "mild_success": "You are put through to six departments. In the end the beam runs out of power by itself and you have all the paperwork.",
            "mild_failure": "The council says it's 'not their beam'. They give you a reference number for it all the same.",
            "failure": "The call handler asks whether you've considered not having a garden. You hang up and sit down in the shed.",
            "critical_failure": "The council sends a letter saying the beam is a 'structure' needing planning permission, with a fine of fourteen pounds. It's backdated.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Fly up and fix it yourself",
            "description": "Saucer pilots know where the little button is.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "You float up the beam, find what is stuck in it (a biscuit) and fix it. The crew are so grateful they mow your lawn from space and pay you for the visit.",
            "success": "It's the little button. It's always the little button. The hen is restored to the ground with dignity.",
            "mild_success": "You fix it, but the gnomes stay up till teatime out of spite.",
            "mild_failure": "It's a newer model than the one you learned on.",
            "failure": "You reverse the beam. The hen is now very high.",
            "critical_failure": "You press what you thought was 'off' and the whole garden moves two doors down.",
            "effects": {"money": "+M", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
