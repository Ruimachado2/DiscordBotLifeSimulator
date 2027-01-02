# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   services_moth_promotion [galactic_services/moth_reference.py]: work_the_till, mop_the_corridors, dress_as_pump_pump_and_wave on a win (next day)
#   services_postcard_from_pump_pump [galactic_services/shuttle_driver_calls.py]: offer_to_move_the_abandoned_saucer on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# Galactic Services: a day's work to pay for the stay. Pays a little, like the
# odd jobs abroad in Flumpania, but doesn't set a job.

EVENT = {
    "id": "services_odd_job",
    "title": "Staff Wanted (Any Species)",
    "place": "galactic_services",
    "weight": 2,
    "description": (
        "A handwritten sign by the cash desk says 'STAFF WANTED (ANY SPECIES). NO "
        "EXPERIENCE NEEDED. NO EXPERIENCE POSSIBLE.' The manager is a gentle moth with "
        "a lanyard. He looks up, sees you and sighs, very softly, in relief.\n\n"
        "'You've got hands,' he says. 'Two. That's nearly the limit.'"
    ),
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "Your degree turns out to be ideal for pricing in eleven dimensions. The moth is delighted.",
                    "failure": "Your degree did not cover Earth money being refused by a till. You're paid in vouchers for a shop that closed in 1904.",
                }
            ],
            "label": "Work the till",
            "description": "It's a till. It has a lot of buttons. Some of the buttons are alive.",
            "critical_success": "You master the till in an hour. Customers queue for your till alone. The moth promotes you to 'Senior Associate' and gives you a day's wages in bonus.",
            "success": "You work the till for a shift, and everyone gets the right change. The moth is delighted.",
            "mild_success": "You work the till. You get the odd price wrong, but you're friendly and the queue is patient.",
            "mild_failure": "You press the wrong button, and the till plays a song. It plays for a very long time.",
            "failure": "The till refuses to take Earth money. You're paid in vouchers for a shop that closed in 1904.",
            "critical_failure": "You press a button marked 'DO NOT'. The till, politely, shuts down the whole mall for ten minutes.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Mop the corridors",
            "description": "It's very long. It's very clean. It's a lot of mopping.",
            "critical_success": "You mop the corridors so thoroughly that they sparkle. The moth, who rarely sees a clean floor, sheds a tear and tips you very well.",
            "success": "You mop for hours, and the floor shines. The moth says 'good work' in a very quiet voice.",
            "mild_success": "You mop most of it. You get paid for most of it. It's fair.",
            "mild_failure": "You mop the same bit three times, and never reach the end. It's a metaphor.",
            "failure": "The mop is alive and doesn't like you. You have a long wrestle, and lose.",
            "critical_failure": "You mop the wrong corridor, and wash away a very old, very important mural.",
            "checks": {"fitness": 1},
            "effects": {"money": "+S", "fitness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["has_job"]},
                    "success": "The floor shines. Nothing at your job back home has ever come up like that. The moth says 'good work'.",
                    "failure": "The mop is alive and wins. Your boss back home would not believe any of this.",
                },
            ],
        },
        {
            "label": "Dress as Pump-Pump and wave",
            "description": "It's a huge plastic suit with a smile painted on. It smells of other people.",
            "critical_success": "You wave so well that children cry with happiness. A crowd forms. The moth gives you a bonus, a hug and a second suit.",
            "success": "You wave for hours, and the children love it. The moth says you're a natural.",
            "mild_success": "You wave. The children love it, but one asks if you're real. You say yes, and mean it.",
            "mild_failure": "The suit gets stuck. You wave for an extra hour, because you can't stop.",
            "failure": "You trip on your tail, and fall into a fountain. The crowd cheers. It's not for you.",
            "critical_failure": "The suit's head comes off, and the children see the person inside. They cry, and so do you.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_galactic_services"]},
                    "success": "You've been through this mall before and know the best bench. You have a nap and a coffee. It's lovely.",
                    "failure": "You know exactly how long the shuttle can take, having waited before. You lie awake doing the sums.",
                }
            ],
            "label": "Say no thanks and rest",
            "description": "You've got enough to worry about.",
            "critical_success": "You rest so well that you wake up feeling like a new person. The moth, from afar, nods in respect.",
            "success": "You have a nap, a coffee and a stare out of a window that isn't there. It's lovely.",
            "mild_success": "You have a rest. It's a bit loud, but you do have a rest.",
            "mild_failure": "You try to rest, but a tannoy says 'YOUR ORDER IS READY' every ninety seconds.",
            "failure": "You can't relax. You lie awake, working out the shuttle times.",
            "critical_failure": "You wake in a locked cupboard marked 'Mops'. It's very peaceful, and slightly damp.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Offer to move the abandoned saucer",
            "description": "It's been blocking pump nine since spring. The moth can't drive it.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "The moth says to move it as far away as you like. You move it to your own back garden, with his blessing and a month's wages.",
            "success": "You carefully drive it away from the pumps and just keep going. You're home, and pump nine is free at last.",
            "mild_success": "You get it home with the handbrake on. It smells of burning the whole way.",
            "mild_failure": "You stall in front of the pumps, three times, while a coach party of crabs watches.",
            "failure": "It has a wheel clamp on it. The clamp is alive, and loves its job.",
            "critical_failure": "You reverse into pump nine. The moth sighs, very softly, and this time he isn't glad.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["escaped_galactic_services"]},
            "money_gained": {"critical_success": "+L"},
        },
        {
            "label": "Work three tills at once",
            "description": "One hand each. The moth has gone quite pale.",
            "critical_failure": "Your hands give each other's change. The mall runs out of money. Yours goes in to make up the difference.",
            "failure": "All three tills start singing.",
            "mild_failure": "You manage two, and the third eats a customer's hat.",
            "mild_success": "A busy shift and a decent wage.",
            "success": "Three queues, no waiting. The moth pays you three ways.",
            "critical_success": "The moth weeps, pays you triple and hangs your photo by the pumps.",
            "conditions": {
                "flags": ["mut_third_arm"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {"critical_failure": -120},
        },
        {
            "label": "Take every night shift",
            "description": "It's always night in here.",
            "critical_failure": "You bite a customer's parcel out of habit.",
            "failure": "A lamp in aisle nine flashes like the sunrise, and you hide for your whole shift.",
            "mild_failure": "You hypnotise the till by accident.",
            "mild_success": "A long, easy shift.",
            "success": "After thirty hours, you're still full of energy. The moth is amazed.",
            "critical_success": "Employee of the month, every month. The moth frames your empty photograph.",
            "conditions": {
                "form": "vampire",
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
