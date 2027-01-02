# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_admin_form_for_forms [bureaucracy/after_admin_form_for_forms.py]: plead_for_napkins on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_admin_form_for_forms, when "plead_for_napkins" went badly.

EVENT = {
    "id": "then_admin_form_for_forms",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_admin_form_for_forms",
        "option": "plead_for_napkins",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Napkin Underground",
    "description": "The Sub-Committee did not like your **request for napkins**. That evening somebody slides a napkin under your door: 'We also write on these. Come to the back of the café.'",
    "options": [
        {
            "label": "Join them",
            "description": "Bring your own napkin.",
            "critical_success": "They are clerks, poets and a lollipop man. They make you Grand Folder and you've never felt so at home.",
            "success": "Good company, good soup and a secret handshake.",
            "mild_success": "A nice evening, though the soup smudges the notes of the meeting.",
            "mild_failure": "They argue all night about how thick napkins should be.",
            "failure": "You wipe your mouth on their most important old napkin.",
            "critical_failure": "The Sub-Committee raids the café and writes your name down twice.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Draft a proper appeal",
            "description": "On actual paper, for once.",
            "critical_success": "Your appeal is so clear that napkins are forgiven, and you with them. The café gives you free soup for a month.",
            "success": "It's accepted. Your record is wiped clean.",
            "mild_success": "It's accepted in part: napkins are lawful on Fridays.",
            "mild_failure": "You write it on a napkin without thinking.",
            "failure": "It comes back asking for Form 9.",
            "critical_failure": "You're ruled to be a repeat offender.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Stay well out of it",
            "description": "You've spent enough of your life on paper things.",
            "critical_success": "They understand, and send you a beautifully folded paper swan as a goodbye.",
            "success": "No more napkins under the door.",
            "mild_success": "Just the one more, wishing you well.",
            "mild_failure": "They keep coming until your hall is full.",
            "failure": "They think you've told on them.",
            "critical_failure": "A committee clerk finds the napkin and thinks you wrote it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
