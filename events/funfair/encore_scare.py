# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_ghost_train [funfair/ghost_train.py]: jump_out_back on a win (in 2 days)
# --- End of story links ---

# By Popular Demand

EVENT = {
    "id": "fair_encore_scare",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "By Popular Demand",
    "description": (
        "Word of your turn on the ghost train has got round. Ray is waiting by the ticket "
        "booth with a sheet, a bucket of cold porridge and a hopeful face."
    ),
    "after": {
        "event": "fair_ghost_train",
        "option": "jump_out_back",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "One more night",
            "description": "The public wants you.",
            "critical_success": "People talk about your last show in whispers. Ray shares the takings and names the second carriage after you.",
            "success": "You get screams all evening and a fair share of the takings.",
            "mild_success": "You're decent, though the porridge goes cold early. Ray manages a few coins.",
            "mild_failure": "The crowd has heard about you and is ready. They scare you instead.",
            "failure": "You slip in your own porridge and finish the night as a sort of pudding.",
            "critical_failure": "You scare the visiting councillor so badly that the whole ride is inspected. Ray won't look at you.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Train a successor",
            "description": "Pass on what you know.",
            "critical_success": "Your pupil is magnificent. They call you Master in front of people, and you allow it.",
            "success": "Ray's new skeleton learns your timing. You feel you've left something behind.",
            "mild_success": "Your pupil gets the jump right but giggles afterwards.",
            "mild_failure": "Your pupil only learns how to hide, and hasn't been found since.",
            "failure": "Your pupil practises on you all evening, without warning.",
            "critical_failure": "Your pupil is far better than you and says so, loudly, into Ray's microphone.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M"},
            "sets": {"flags": ["mood_smug"]},
        },
        {
            "label": "Stop while you're the best",
            "key": "retire_at_the_top",
            "description": "Leave them wanting more.",
            "critical_success": "Your refusal only adds to the legend. Ray hangs your sheet in the booth like a football shirt.",
            "success": "Ray understands. You part with a firm handshake and a free ride.",
            "mild_success": "Ray takes it quite well, after a bit of sighing.",
            "mild_failure": "Ray sighs the whole time and makes you feel terrible.",
            "failure": "Ray tells the queue you've lost your nerve. They boo, kindly.",
            "critical_failure": "Ray gets the porridge anyway. You walk home wearing it.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
