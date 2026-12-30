# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_escalator_scarf [freak_accidents/after_freak_escalator_scarf.py]: shout_for_help on a win (in 2 to 8 days)
#   after_freak_escalator_scarf_badly [freak_accidents/after_freak_escalator_scarf_badly.py]: shout_for_help on a loss (in 2 to 8 days)
# --- End of story links ---

# An escalator catches the end of your scarf and won't let go.

EVENT = {
    "id": "freak_escalator_scarf",
    "title": "The Escalator Wants Your Scarf",
    "description": (
        "You're riding the escalator in the shopping centre when the end of your lovely long "
        "scarf slips between the steps. The escalator tastes it. It likes it. It's now eating "
        "the scarf, slowly, and you're attached to the other end.\n\n"
        "The emergency stop button has a sign on it: 'OUT OF ORDER. SORRY.'"
    ),
    "options": [
        {
            "label": "Tug it free",
            "description": "Pull. Pull like your life depends on it.",
            "critical_success": "One mighty yank and the scarf comes free with a twang. The escalator burps. You walk off a hero.",
            "success": "A good tug and you're free, minus a bit of fringe. The escalator can keep that.",
            "mild_success": "It comes free after a long tussle. Your neck is sore, but your neck is still there.",
            "mild_failure": "You pull, the escalator pulls harder. You're dragged up and dumped at the top, wheezing.",
            "failure": "The escalator wins the tug of war and you're rolled up the steps like a carpet.",
            "critical_failure": "The escalator takes a deep breath and swallows the rest of the scarf.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Eaten scarf-first by a shopping centre escalator",
        },
        {
            "label": "Run the wrong way to keep up",
            "description": "If you keep pace with it, it can't reel you in.",
            "critical_success": "You run on the spot for an hour until an engineer finally arrives. You've never been so fit.",
            "success": "You jog backwards until the escalator gets bored and spits the scarf out.",
            "mild_success": "You manage it until a security guard switches it off. Very sweaty, but fine.",
            "mild_failure": "Your legs give out and you're carried to the top in a heap.",
            "failure": "You trip, and the escalator gives you a ride, face down, all the way up.",
            "critical_failure": "You run so hard the escalator speeds up to match. It wasn't built to stop.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Ran down an up escalator until it won",
        },
        {
            "label": "Unwind yourself from the scarf",
            "description": "Let it go. It's only knitwear.",
            "critical_success": "You spin out of the scarf like a ballerina and step off gracefully. Someone gives you a round of applause.",
            "success": "You unwind and let the escalator have it. Grandma will understand. Probably.",
            "mild_success": "You get out of it, with only a mild case of carpet burn.",
            "mild_failure": "You get tangled in the unwinding and fall over at the top.",
            "failure": "You unwind the wrong way and tie yourself to the handrail.",
            "critical_failure": "You're free, but your grandma saw the whole thing on the shop's CCTV.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "freak_stuck_zip_coat"}]},
                    "success": "After the great zip incident, you are calm with clothing. You unwind, let the escalator have it and walk off.",
                    "failure": "First the zip, now this. Your winter clothes are plainly against you. You end up tied to the handrail.",
                },
            ],
        },
        {
            "label": "Shout for help",
            "description": "Somebody in this shopping centre has a spanner.",
            "critical_success": "A whole team of engineers abseils down from the food court. You're out in seconds, and they give you a voucher.",
            "success": "A caretaker hits the escalator with a broom and it lets go. Old-fashioned, but it works.",
            "mild_success": "Help arrives eventually. You've had to ride up and down eleven times.",
            "mild_failure": "People think it's performance art and throw coins.",
            "failure": "Nobody comes. You're stuck there until closing time.",
            "critical_failure": "Your shouting sets off the fire alarm. You're carried out with the escalator still attached.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "money_gained": {"mild_failure": "+XS", "critical_success": "+S"},
        },
    ],
}
