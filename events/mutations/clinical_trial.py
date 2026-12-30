# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_mutation_clinical_trial [mutations/after_mutation_clinical_trial.py]: ask_what_the_side_effects_are on a loss (in 2 to 8 days)
# --- End of story links ---

# A clinical trial with very particular side effects.

EVENT = {
    "id": "mutation_clinical_trial",
    "weight": 0.15,
    "title": "Volunteers Wanted",
    "description": (
        "A leaflet on a lamp post: 'PAID CLINICAL TRIAL. Easy money. Some side effects.' "
        "The lab is in a portakabin behind the garden centre. The scientist is "
        "wearing two lab coats, one on top of the other.\n\n"
        "There are three pills on the tray: a blue one, a red one and a striped one."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Take the blue pill",
            "description": "Blue is calm. Blue is safe.",
            "critical_success": "You can hear what the scientist is thinking. They're thinking 'it worked!'. You're paid double and you can hear everyone's thoughts now. Everyone's.",
            "success": "A day later, you start hearing people's thoughts. The trial pays well, and the voices are mostly about lunch.",
            "mild_success": "You get paid, and on the bus home you hear the driver think about crisps. It doesn't stop.",
            "mild_failure": "The blue pill makes you hiccup in Morse code for a week. You still get paid, a bit.",
            "failure": "You turn blue. Just for a fortnight. The trial pays you in vouchers.",
            "critical_failure": "The blue pill sends you to sleep for three days. You wake up in a different portakabin, and nobody will say why.",
            "checks": {"health": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"health": "-M"},
            "money_gained": {"mild_failure": "+XS"},
            "sets": {"flags": ["mut_telepathy"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_telepathy"]},
                    "critical_success": "You could already hear what the scientist was thinking. Now you can hear it in stereo. You answer three questions they hadn't asked yet and you're paid double.",
                    "success": "You could hear everyone's thoughts already, so nothing changes. The scientist writes 'no side effects', thinks 'at last!' and pays well.",
                    "mild_success": "You get paid. On the bus home the driver is still thinking about crisps, exactly as he was on the way there.",
                }
            ],
        },
        {
            "label": "Take the red pill",
            "description": "Red is bold. Red is exciting.",
            "critical_success": "You wake up with a third arm, fully working and extremely useful. The scientist cries with joy and doubles your pay.",
            "success": "A week later, a third arm sprouts from your side. It works perfectly. The money is very good.",
            "mild_success": "You get paid, and a small third arm appears. It grows to full size over a fortnight. You're not sure how to feel.",
            "mild_failure": "The red pill gives you a rash in the shape of a third arm. Just a rash. You're paid in garden centre vouchers.",
            "failure": "The red pill makes you sneeze every time you see the colour red. Traffic lights are a nightmare.",
            "critical_failure": "The red pill gives you a fever and a strong opinion about jazz. Neither goes away for a month.",
            "checks": {"health": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"health": "-M"},
            "sets": {"flags": ["mut_third_arm"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_third_arm"]},
                    "critical_success": "The third arm you already have starts taking notes for the scientist, in lovely handwriting. They cry with joy and double your pay.",
                    "success": "You wait a week for a third arm, then remember you've got one. The money is very good all the same.",
                    "mild_success": "You get paid, and your third arm comes up a bit freckly. You're not sure how to feel.",
                }
            ],
        },
        {
            "label": "Take the striped pill",
            "description": "Nobody knows what the stripes mean.",
            "critical_success": "The striped pill does something nobody planned for. You change in a way the scientist has to look up. They pay you triple to keep quiet.",
            "success": "Something new is happening to your body. Neither you nor the scientist knows what. They pay you a lot to come back.",
            "mild_success": "You feel strange for a week, and then something about you is definitely different. The money's fine.",
            "mild_failure": "Nothing happens, apart from your hair going stripy. You're paid half.",
            "failure": "The stripes turn out to be a warning. You spend a week in bed feeling like a zebra.",
            "critical_failure": "You react badly to the stripes and the portakabin's alarms go off. You wake up in hospital with no pay and a very long form.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"money": "+L"},
            "failure_effects": {"health": "-L"},
            "money_gained": {"mild_failure": "+S"},
            "sets": {"flags": ["mut_random"]},
        },
        {
            "label": "Ask what the side effects are",
            "description": "Read the small print.",
            "critical_success": "The scientist hands you the small print. You spot three mistakes, correct them, and are named honorary consultant on the spot.",
            "success": "The small print is terrifying. You leave with your body unchanged and a free biro.",
            "mild_success": "The scientist explains for an hour. You understand nothing, but you get a cup of tea.",
            "mild_failure": "The list of side effects is so long it comes on a roll. You read the first metre and go home worried.",
            "failure": "The scientist is offended you asked and puts you on a list. You don't know what list.",
            "critical_failure": "You read 'may cause sudden gills' and faint. You wake up in the portakabin's car park.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"mutations": {"min": 1}},
                    "success": "The scientist looks at your current arrangement and says 'clearly you know'. You leave unchanged with a free biro.",
                    "failure": "'Bit late for questions, by the look of you,' says the scientist, and adds you to a list.",
                }
            ],
        },
    ],
}
