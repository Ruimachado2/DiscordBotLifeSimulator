# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wolf_pack_picnic [werewolf/pack_picnic.py]: challenge_brenda_to_be_alpha on a win (in 4 to 10 days)
# --- End of story links ---

# Days after winning the alpha challenge: being alpha comes with paperwork, and Brenda.

EVENT = {
    "id": "wolf_brenda_rematch",
    "forms": ["werewolf"],
    "once": True,
    "after": {
        "event": "wolf_pack_picnic",
        "option": "challenge_brenda_to_be_alpha",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "title": "Brenda Wants a Word",
    "description": "Being alpha, it turns out, means the rota, the scotch egg fund and Brenda. She is on your step with a ring binder. 'You won it,' she says. 'Now run it. Or give it back nicely.'",
    "options": [
        {
            "label": "Run the pack properly",
            "description": "Agenda, minutes, any other business.",
            "critical_success": "Your rota is so good that Brenda weeps into her hairnet. The pack howls your name, in order of the agenda.",
            "success": "The meeting finishes before moonrise. Unheard of. Brenda takes notes.",
            "mild_success": "You manage the rota, but the scotch egg fund is a mystery.",
            "mild_failure": "Two wolves are booked for the same moon.",
            "failure": "The meeting ends in a heap of growling.",
            "critical_failure": "You've lost the scotch egg money. Nobody will ever forgive you.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+L", "stress": "+XS"},
        },
        {
            "label": "Make Brenda your deputy",
            "description": "She does the work, you get the hat.",
            "critical_success": "The finest partnership in woodland history. She brings you a pie every full moon.",
            "success": "Brenda accepts, pretends she didn't want to and has the binder reorganised by teatime.",
            "mild_success": "She accepts, but keeps the good hat.",
            "mild_failure": "She takes the job and, slowly, everything else.",
            "failure": "She says she is nobody's deputy, loudly, on your step.",
            "critical_failure": "She takes over the pack, using the Pomeranian.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Give her the title back",
            "conduct": "kind",
            "description": "With a small speech.",
            "critical_success": "Brenda is so moved she names a scotch egg after you. You're free, adored and not on any rota.",
            "success": "She takes it back with grace. You sleep through the next meeting, which is your right.",
            "mild_success": "She takes it back, and puts you on washing up.",
            "mild_failure": "She says it's no fun if you hand it over, and leaves you the binder.",
            "failure": "The pack decides you lack commitment.",
            "critical_failure": "You give it to the wrong Brenda.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Challenge her to fetch, best of three",
            "description": "Settle it like adults.",
            "critical_success": "You catch all three in mid-air. Brenda concedes the title, the binder and the Pomeranian's respect.",
            "success": "Two out of three. The pack agrees it was a fair and very silly contest.",
            "mild_success": "A draw, decided by the Pomeranian, who refuses to vote.",
            "mild_failure": "Brenda has been practising.",
            "failure": "You run into the same tree as before.",
            "critical_failure": "The frisbee lands in the river, and so do you, with the binder.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
