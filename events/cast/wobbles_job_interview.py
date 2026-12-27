# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_wobbles_staff_pass [cast/wobbles_staff_pass.py]: let_him_feed_you_answers on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Captain Wobbles tags along to a job interview, to help.

EVENT = {
    "id": "cast_wobbles_job_interview",
    "title": "Your Referee Has Arrived",
    "stages": ["adult"],
    "weight": 2,
    "conditions": {"cast": {"wobbles": "met"}, "flags": ["-has_job"]},
    "description": "You have a job interview. You are sitting up straight and sounding employable when {wobbles} strolls in, wearing a tie, and takes the empty seat on the panel. Nobody else can see him.\n\n'Carry on,' he says. 'I'm your reference.'",
    "options": [
        {
            "label": "Ignore him completely",
            "conduct": "selfish",
            "description": "Eyes on the living people.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_wobbles_returns",
                                "outcome": "any",
                                "option": "tell_him_you_re_too_old_for_this",
                            },
                        ],
                    },
                    "success": "You told him you were too old for this, and you prove it. You never once look at him, and the job is yours.",
                    "failure": "He puts his hat on the manager. 'Too old, are we?' You snort during a question about teamwork. No job.",
                },
            ],
            "critical_success": "You answer every question while he dances on the table. 'Unshakeable focus,' says the panel, and hires you on the spot.",
            "success": "You never once look at him. The job is yours.",
            "mild_success": "You only say 'shush' once. They take you on anyway.",
            "mild_failure": "Your eyes keep sliding to the empty chair. They give the job to someone who looks at people.",
            "failure": "He puts his hat on the manager. You snort with laughter during a question about teamwork. No job.",
            "critical_failure": "He sings. You shout 'NOT NOW' at the manager's left ear. You are shown out.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["has_job"], "income": 10, "cast": {"wobbles": "-1"}},
            "failure_sets": {"cast": {"wobbles": "-1"}},
        },
        {
            "label": "Let him feed you answers",
            "description": "He's sat through plenty of tea parties.",
            "critical_success": "His answers are wise, kind and somehow about budgets. The panel is moved and offers you the job before you've stood up.",
            "success": "'Say you're good at seeing what others miss.' It goes down very well, and you get the job.",
            "mild_success": "You repeat one of his answers about sea battles. They think it's a metaphor and hire you.",
            "mild_failure": "You repeat him word for word, including 'arr'. They'll let you know.",
            "failure": "His idea of your greatest weakness is that you wet the bed until you were five. You say it before thinking. No job.",
            "critical_failure": "You demand imaginary back pay as a starting salary, in his voice. The interview ends early.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["has_job"], "income": 10, "cast": {"wobbles": "+2"}},
            "failure_sets": {"cast": {"wobbles": "-1"}},
        },
        {
            "label": "Introduce him to the panel",
            "conduct": "honest",
            "description": "Honesty is a strength.",
            "critical_success": "The manager goes quiet, then asks after her own old friend, a giraffe. You talk for an hour and leave with the job.",
            "success": "They decide it's a bold test of their open-mindedness, and pass it by hiring you.",
            "mild_success": "There's a long pause. They hire you, and pull up a chair for him to be on the safe side.",
            "mild_failure": "They nod politely at the wrong chair and the interview never quite recovers.",
            "failure": "They ask if you need a glass of water and someone to call. You don't get the job.",
            "critical_failure": "He refuses to shake hands, you apologise on his behalf, and security walks you to the door.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["has_job"], "income": 10, "cast": {"wobbles": "+1"}},
            "failure_sets": {"cast": {"wobbles": "-1"}},
        },
        {
            "label": "Excuse yourself and have a word",
            "description": "In the corridor. Quietly.",
            "critical_success": "He only wanted to see you do well. He waits outside, you're brilliant, and they offer you the job there and then.",
            "success": "He agrees to wait by the pot plant. The rest goes smoothly and you're hired.",
            "mild_success": "He waits, mostly. You get the job, despite a face at the little window.",
            "mild_failure": "The panel hears you bargaining with a pot plant. It costs you the job.",
            "failure": "He takes the huff and you can't stop worrying about him. Your answers are all over the place. No job.",
            "critical_failure": "The corridor door locks behind you. By the time you're let back in, someone else has the job.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["has_job"], "income": 10},
            "failure_sets": {"cast": {"wobbles": "-1"}},
        },
    ],
}
