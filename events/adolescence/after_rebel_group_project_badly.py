# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_group_project [adolescence/group_project.py]: make_the_group_do_their_bits on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows rebel_group_project, when "make_the_group_do_their_bits" went badly.

EVENT = {
    "id": "after_rebel_group_project_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rebel_group_project",
        "option": "make_the_group_do_their_bits",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Presentation Day",
    "description": "You tried to make your group do their bits, and it got you nowhere. Today you all have to **stand up and present it**, and the others are looking at you as though you've got a plan.",
    "options": [
        {
            "label": "Wing the whole thing",
            "description": "Make it up, and talk until the bell goes",
            "critical_success": "You talk about steam with such feeling that the teacher forgets to ask who did what. Top marks.",
            "success": "You pretend to know all about mills until the bell. It goes surprisingly well.",
            "mild_success": "You get through it, though you call a spinning machine 'a sort of horse'.",
            "mild_failure": "You last three minutes and then describe the same chimney twice.",
            "failure": "Your mind goes blank at 'Industrial'. It stays blank through 'Revolution'.",
            "critical_failure": "You invent a king of steam. The teacher asks for dates, and you invent those too.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Give everyone a line",
            "description": "Write it on cards, hand them out",
            "critical_success": "Everyone reads their card perfectly. They look astonished at themselves, and so does the teacher.",
            "success": "The cards work. Nobody has to think, which suits them.",
            "mild_success": "Most of the cards get read, two of them in the right order.",
            "mild_failure": "Someone reads your stage directions out loud.",
            "failure": "The cards are swapped round and the factories are built before anyone invents them.",
            "critical_failure": "One card is eaten. It was the conclusion.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Tell the teacher how it went",
            "description": "Say who did what",
            "critical_success": "The teacher listens, nods, and marks you on your own. It is a very good mark.",
            "success": "The teacher thanks you for being straight and takes it into account.",
            "mild_success": "The teacher sighs and says group work is like that, which is half a win.",
            "mild_failure": "The teacher says learning to work together was the point, and writes something down.",
            "failure": "Your group hears every word. Nobody is friendly to you at lunch.",
            "critical_failure": "The teacher holds a long circle discussion about feelings. You are in the middle.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "honest",
        },
    ],
}
