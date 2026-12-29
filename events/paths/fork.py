# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   path_committee_1 [paths/committee_1.py]: committee (in 2 to 5 days), if its conditions hold
#   path_crime_1 [paths/crime_1.py]: crime (in 2 to 5 days), if its conditions hold
#   path_llama_1 [paths/llama_1.py]: llama (in 2 to 5 days), if its conditions hold
#   path_stage_1 [paths/stage_1.py]: stage (in 2 to 5 days), if its conditions hold
# --- End of story links ---

# At AGE_TO_CHOOSE_PATH (engine/day.py books it): pick a path, or none.

EVENT = {
    "id": "path_fork",
    "followup_only": True,
    "once": True,
    "title": "Four Doors",
    "description": "The corridor at the job centre has **four doors** that weren't there last week. A committee agenda is pinned to one. One smells of the back of a van. One has a llama leaflet taped to it, and behind the last somebody is doing scales.\n\n**Go through one and the others are shut for good.** You can also just go home.",
    "options": [
        {
            "label": "The committee door",
            "description": "Agendas, minutes and biscuits.",
            "key": "committee",
            "critical_success": "They've been waiting for you since 1974. You're given the good chair at once.",
            "success": "You're welcomed in and handed a lanyard.",
            "mild_success": "You're in, at the draughty end.",
            "mild_failure": "You're in, and immediately on the drains.",
            "failure": "You're in, and somehow you're taking the minutes.",
            "critical_failure": "You're in, having walked into the chair. Literally.",
            "choice_sets": {"flags": ["path_committee"]},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "The van door",
            "description": "Things that fell off the back of it.",
            "key": "crime",
            "critical_success": "Big Lenny takes one look and gives you a cut of the week.",
            "success": "You're in. There's a drawer of spare watches, and one's yours.",
            "mild_success": "You're in, on a trial basis, mostly lifting.",
            "mild_failure": "You're in, and you've already paid for the petrol.",
            "failure": "You're in, and already hiding from someone.",
            "critical_failure": "You're in. The van has just been clamped with you inside.",
            "choice_sets": {"flags": ["path_crime"]},
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "The llama door",
            "description": "To join the Cult of the Lesser Llama, properly.",
            "key": "llama",
            "critical_success": "The Lesser Llama looks at you and does not spit. Nobody's seen that in years.",
            "success": "You're welcomed with a warm scarf and a leaflet rota.",
            "mild_success": "You're in. You get the small leaflets.",
            "mild_failure": "You're in, after a long talk about humility.",
            "failure": "You're in, and your phone won't stop saying 'llama'.",
            "critical_failure": "You're in. You're on the spitting side of the room.",
            "choice_sets": {"flags": ["path_llama", "llama_follower"]},
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "The stage door",
            "description": "Somebody's got to be looked at.",
            "key": "stage",
            "critical_success": "The director weeps at your walk across the room.",
            "success": "You're cast on the spot, with a line.",
            "mild_success": "You're cast as a second bystander.",
            "mild_failure": "You're in, painting the scenery.",
            "failure": "You're in, and the trapdoor works.",
            "critical_failure": "You're in. You're the back of a horse.",
            "choice_sets": {"flags": ["path_stage"]},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Go home",
            "description": "All doors are somebody's trouble.",
            "critical_success": "On the way you find a note in a gutter and a whole quiet evening.",
            "success": "A lovely walk home. Nothing wants you.",
            "mild_success": "Home, with chips.",
            "mild_failure": "You wonder about the doors all night.",
            "failure": "The doors seem to have been fire exits. You set one off.",
            "critical_failure": "One of the doors follows you home and stands in the hall all week.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
