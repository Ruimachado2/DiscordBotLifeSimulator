# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_barrys_sphinx [money_madness/barrys_sphinx.py]: stage_an_intervention on a loss (in 6 to 14 days)
# --- End of story links ---

# Part three of uncle Barry's monuments: the intervention didn't work.

EVENT = {
    "id": "money_barrys_colossus",
    "stages": ["young_adult", "adult"],
    "title": "The Colossus of Barry",
    "description": "As you will remember, your attempt to stop Uncle Barry did not work. Now there is a fifty-foot wire frame behind the garden centre, shaped like Uncle Barry holding a trowel. It has one leg.\n\nThere has been a planning meeting. The notes say you will make the left leg.",
    "after": {
        "event": "money_barrys_sphinx",
        "option": "stage_an_intervention",
        "outcome": "loss",
        "in_days": [6, 14],
    },
    "once": True,
    "options": [
        {
            "label": "Build the left leg",
            "description": "The meeting notes say it is your job.",
            "critical_success": "Your leg is so good that a sculpture trust buys the whole Colossus and pays the builders. Barry weeps into the trowel.",
            "success": "A fine leg. The Colossus stands, coach parties come, and the family takings are shared.",
            "mild_success": "It is shorter than the right one. Barry says the statue is taking a big step.",
            "mild_failure": "The knee is on backwards. Barry likes it, sadly.",
            "failure": "The leg folds in a breeze and takes the trowel with it.",
            "deadly": "Sat on by their own half of a giant statue",
            "critical_failure": "The whole Colossus sits down on the garden centre, left leg first. You're under the left leg. Barry says, very quietly, that he did ask about the screws.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"money": "+M", "fitness": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Bring your mum to the meeting",
            "description": "Call the one person he listens to.",
            "critical_success": "Mum says 'Barry.' Only that. He sells the pallets and hands you the profit for your trouble.",
            "success": "Mum looks at the leg, then at Barry. The project is over by lunch.",
            "mild_success": "Mum agrees he can finish the trowel and nothing else.",
            "mild_failure": "Mum gets interested. She has ideas about the hat.",
            "failure": "Mum is now project manager. You're doing both legs.",
            "critical_failure": "Mum and Barry fall out so badly that Christmas is split across two car parks, and you host both.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Move the meeting and do not tell him",
            "key": "move_the_meeting_and_don_t_tell_him",
            "description": "No meeting, no leg.",
            "critical_success": "Barry turns up to an empty room, takes it as a sign and takes up very small model villages instead.",
            "success": "The project stalls. The one leg becomes a popular bird perch.",
            "mild_success": "It stalls until spring, at least.",
            "mild_failure": "He finds the new venue. He brought the trowel.",
            "failure": "He tells the family you're sabotaging his legacy.",
            "critical_failure": "He builds the left leg himself, from your shed. All of your shed.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+XS"},
        },
    ],
}
