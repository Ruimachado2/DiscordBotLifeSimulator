# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_ultimatum [affairs/ultimatum.py]: promise_to_leave_soon on a win (in 5 days)
# May book:
#   affair_caught [affairs/caught.py]: end_it_with_lover, ghost_them on a loss (in 2 days), if its conditions hold
#   affair_lover_steps_up [affairs/lover_steps_up.py]: leave_partner_for_lover on a win (in 3 days), if its conditions hold
#   affair_ultimatum [affairs/ultimatum.py]: promise_to_leave_soon on a win (in 5 days), if its conditions hold
# --- End of story links ---

# The Ultimatum: a secret lover wants the character to leave their partner

EVENT = {
    "id": "affair_ultimatum",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": ["dating", "married"],
        "lovers": {"min": 1},
        "flags": ["-open_relationship"],
    },
    "title": "You Have to Choose",
    "description": (
        "{lover} is tired of Thursdays. They want weekends, birthdays, and "
        "to be in the photos.\n\n"
        "'It's me or {partner},' they say, and they mean it. They've already "
        "bought a toothbrush for your place."
    ),
    "options": [
        {
            "label": "Leave {partner} for {lover}",
            "description": "Follow your heart. Pack your bags.",
            "critical_success": "You leave {partner}, who takes it surprisingly well and admits they'd been planning the same thing. {lover} is waiting with flowers.",
            "success": "You leave {partner}. It's painful, but {lover} is thrilled and already talking about making it official.",
            "mild_success": "You leave {partner}. It's messy and there's a dispute over the toaster, but {lover} is happy.",
            "mild_failure": "You can't do it. You stand in the hallway with a suitcase for an hour, then unpack. {lover} is not impressed.",
            "failure": "You lose your nerve. {lover} sighs and says they'll wait 'a bit longer'. Their patience is visibly thin.",
            "critical_failure": "You lose your nerve, and {partner} finds the suitcase. Questions are asked. You answer them badly.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"partner": "single"},
            "followup": {"event": "affair_lover_steps_up", "in_days": 3},
        },
        {
            "label": "Promise to leave 'soon'",
            "description": "Buy some time. A classic.",
            "critical_success": "{lover} believes you, kisses you, and says they'll wait as long as it takes. Somehow you've bought yourself years.",
            "success": "{lover} agrees to wait. You've bought yourself a few months, though they've written the date in their diary.",
            "mild_success": "{lover} agrees to wait, but has started a countdown on their fridge.",
            "mild_failure": "{lover} has heard 'soon' before. They end it.",
            "failure": "{lover} laughs, ends it, and keeps the toothbrush.",
            "critical_failure": "{lover} ends it, and keeps your hoodie, your toothbrush and your favourite mug to remember all those times you said 'soon'.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": -20, "stress": 15},
            "failure_sets": {"lovers": "-1"},
            "followup": {"event": "affair_ultimatum", "in_days": 5},
            "critical_failure_sets": {"flags": ["mood_heartbroken"]},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "End it with {lover}",
            "description": "Choose {partner}. Do it kindly.",
            "critical_success": "{lover} takes it with grace, wishes you well and leaves. You feel lighter than you have in months.",
            "success": "It's sad, but {lover} accepts it. The affair is over.",
            "mild_success": "{lover} accepts it, after three hours and a box of tissues. The affair is over.",
            "mild_failure": "{lover} refuses to be dumped and says {partner} deserves to know.",
            "failure": "{lover} refuses to accept it and starts typing a message to {partner}.",
            "critical_failure": "{lover} refuses to accept it and arrives at your door the next morning with a box of your things, and a speech.",
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+XS"},
            "failure_effects": {"stress": "+L"},
            "sets": {"lovers": "-1"},
            "failure_followup": {"event": "affair_caught", "in_days": 2},
        },
        {
            "label": "Disappear on them",
            "key": "ghost_them",
            "description": "Change your number. Move cafés. Never speak of it.",
            "critical_success": "You vanish so completely that {lover} wonders if you were ever real. The affair is over.",
            "success": "You go quiet, and they understand. The affair is over.",
            "mild_success": "You go quiet. It takes a few weeks of unanswered texts, but the affair is over.",
            "mild_failure": "{lover} doesn't understand the silence, and turns up at your work. Now it's serious.",
            "failure": "{lover} doesn't give up and starts following {partner} everywhere online.",
            "critical_failure": "{lover} doesn't give up and joins {partner}'s book club.",
            "performance_lost": {"mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_failure": "{lover} doesn't give up, and turns up at your door. Now it's serious.",
                }
            ],
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"lovers": "-1"},
            "failure_followup": {"event": "affair_caught", "in_days": 2},
        },
    ],
}
