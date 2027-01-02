# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_snooker_lift [celebrity_encounters/snooker_lift.py]: play_imaginary_snooker on a win (in 3 to 10 days)
# --- End of story links ---

# The snooker champion from the lift wants a proper frame.

EVENT = {
    "id": "celeb_dennis_rings",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Dennis Rings",
    "description": "Dennis 'The Chalk' Pomfrey, from the stuck lift, has tracked you down. There is an exhibition night at the snooker club, his partner has a bad wrist, and he has told everyone about your imaginary game.\n\nThis time there is a real table.",
    "after": {
        "event": "celeb_snooker_lift",
        "option": "play_imaginary_snooker",
        "outcome": "win",
        "in_days": [3, 10],
    },
    "once": True,
    "options": [
        {
            "label": "Play on the real table",
            "description": "With real balls. How different can it be?",
            "critical_success": "You pot the lot. Dennis has to sit down. The club puts your photo next to his, slightly higher.",
            "success": "You win your frame on the final black and the whole room stands.",
            "mild_success": "You lose narrowly, and Dennis tells people you were being generous.",
            "mild_failure": "The real balls are much heavier than the imaginary ones.",
            "failure": "You tear the table cloth. Everyone in the room gasps and stays silent.",
            "critical_failure": "The white ball flies out of the window and Dennis stares after it for a long time.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
        {
            "label": "Ask to play it imaginary again",
            "description": "Do what you're good at.",
            "critical_success": "The club has never seen anything like it. Two hundred people watch an empty table in total silence, then carry you out.",
            "success": "The crowd takes to it at once. Somebody swears they saw the pink go down.",
            "mild_success": "It goes well, though the referee keeps putting invisible balls back on the table.",
            "mild_failure": "A man at the back says there are no balls. He is asked to leave, but the mood has gone.",
            "failure": "You and Dennis disagree about where the imaginary blue is, for an hour.",
            "critical_failure": "You lean on the imaginary table and go straight down.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Keep the score",
            "description": "Somebody has to move the little score pegs.",
            "critical_success": "You keep score so beautifully that Dennis dedicates the evening to you.",
            "success": "A lovely quiet night, a half of shandy and a sausage roll, fresh this time.",
            "mild_success": "You lose count once. Dennis covers for you.",
            "mild_failure": "You count the score wrong and start a big fight between two retired postmen.",
            "failure": "You cough on his winning shot.",
            "critical_failure": "You score for the wrong side all night. Dennis is too polite to say until the trophy has gone.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
