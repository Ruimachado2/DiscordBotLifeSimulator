# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_self_assessment_form [work/after_work_self_assessment_form.py]: give_yourself_all_fives on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Self-Assessment Form

EVENT = {
    "id": "work_self_assessment_form",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Self-Assessment Form",
    "description": (
        "It is review season, and HR has sent a form asking you to rate yourself from one to five on 'Synergy', "
        "'Ownership' and 'Being a Self-Starter'. There is also a box labelled 'Anything else?'.\n\n"
        "You have, in truth, spent most of the year eating crisps and looking busy."
    ),
    "options": [
        {
            "label": "Give yourself all fives",
            "description": "Confidence is the whole job.",
            "critical_success": "The boss is so impressed by your confidence that she gives you a bonus and a pat on the shoulder.",
            "success": "Nobody argues with fives, and your review is glowing, if a bit puzzled.",
            "mild_success": "You get a small nod, and a raised eyebrow that says 'we shall see'.",
            "mild_failure": "The boss gives you threes and a list of examples where you were not a five.",
            "failure": "A colleague reads your form over your shoulder and tells the whole kitchen.",
            "critical_failure": "The boss sends the form to your whole team with a note saying 'for comparison'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "course_certificate",
                        ],
                    },
                    "success": "All fives, with the gold-sticker certificate stapled on as evidence. Nobody dares to argue.",
                    "mild_success": "Fives all round. The certificate gets one of them past your manager.",
                    "failure": "You attach your evening class certificate. A colleague asks what it has to do with Synergy and tells the whole kitchen.",
                },
            ],
        },
        {
            "label": "Be brutally honest",
            "conduct": "honest",
            "description": "One star for Ownership. It is a fair mark.",
            "critical_success": "The boss admires your honesty so much that she gives you a mentor and a plant.",
            "success": "Your honesty is a surprise, and the review is kind and quite useful.",
            "mild_success": "The boss writes 'self-aware' in the notes, which could mean anything.",
            "mild_failure": "The boss agrees with all of your low marks, and adds two more.",
            "failure": "The honest form goes into your file and it is read by someone you do not like.",
            "critical_failure": "The form is read out in a team meeting as an example of 'what not to do'.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"stress": "-S", "money": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_dragon_assessor",
                                "option": "count_the_gnomes_fairly",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You assess yourself as strictly as you once assessed four hundred gnomes. HR has never seen a form with all the sums shown, and the review is kind and useful.",
                    "failure": "You count your own achievements twice, the way you counted for Mr Smouldersby. The total goes down the second time, and it's all in your file.",
                }
            ],
        },
        {
            "label": "Write an enormous essay in 'Anything else?'",
            "description": "If in doubt, use words.",
            "critical_success": "The essay is so dazzling that three managers quote it, and a promotion is hinted at.",
            "success": "It reads well, and the boss says it was the best part of her week.",
            "mild_success": "Nobody reads it past the first page, but you feel good.",
            "mild_failure": "It is too long and the form crashes twice, losing your work.",
            "failure": "The essay wanders all over the place, and ends with a long paragraph about a stapler.",
            "critical_failure": "You accidentally paste in your shopping list and a complaint about the car park.",
            "checks": {"intelligence": 1, "stress": 1},
            "effects": {"stress": "+S", "social": "+S"},
        },
        {
            "label": "Ask a colleague to fill it in for you",
            "description": "Someone less shy can write it.",
            "critical_success": "Your friend writes a stunning review and you share a long, relaxed lunch to celebrate.",
            "success": "A fair, kind review that you could never have written about yourself.",
            "mild_success": "The review is good, though it calls you 'a very good listener, mostly'.",
            "mild_failure": "Your colleague tells you they used a joke about your hat, and the joke is long.",
            "failure": "Your colleague writes the form in a rush and misspells your name twice.",
            "critical_failure": "Your colleague writes it all as a poem, and the boss is moved to forward it to HR.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
    ],
}
