# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_sandcastle_surveyor [weird_jobs/sandcastle_surveyor.py]: help_him_build_a_better_one on a win (in 5 to 12 days)
# --- End of story links ---

# Follows helping Wilf with his castle (job_sandcastle_surveyor).

EVENT = {
    "id": "job_wilf_returns",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "Second-in-Command",
    "description": "A letter has arrived in crayon, addressed to 'My Second In Command'. Wilf, of the sand tower, has a problem. A bigger child has built a bigger castle next door, with flags. High tide is at four.",
    "after": {
        "event": "job_sandcastle_surveyor",
        "option": "help_him_build_a_better_one",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "options": [
        {
            "label": "Report for duty",
            "description": "Bring your own spade.",
            "critical_success": "You build sea defences so good that both castles survive. There is a peace, a ceremony and a lolly stick medal.",
            "success": "Wilf's tower gets a second floor and a flag made of your sock. It is clearly the better castle.",
            "mild_success": "It's a draw. Wilf says a draw is fine for now.",
            "mild_failure": "You follow orders exactly. The orders were not good.",
            "failure": "The tide takes both castles. Wilf looks at you as if you were a soldier lost in battle.",
            "critical_failure": "You sit on the castle's main tower. Wilf takes away your title in front of the whole beach.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "checks": {"fitness": 1},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Negotiate with the other side",
            "description": "The bigger child has a name and it's Ottilie.",
            "critical_success": "Ottilie and Wilf join their moats. It's the largest sand kingdom on record and you're made chancellor.",
            "success": "Ottilie agrees to share the flags. Wilf shakes her hand with his sandy one.",
            "mild_success": "A truce is agreed until ice cream.",
            "mild_failure": "Ottilie wants paying in shells. You have three.",
            "failure": "Both children agree the problem is the grown-up.",
            "critical_failure": "Ottilie's mum thinks you're bothering her daughter and calls the lifeguard.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Send your apologies",
            "description": "In crayon, to be fair.",
            "critical_success": "Wilf replies with a drawing of you, promoted, for honesty.",
            "success": "He writes back that he managed. There's a picture of a very large wall.",
            "mild_success": "He says it's all right, in a way that means it isn't.",
            "mild_failure": "He draws you with a very small head.",
            "failure": "You are demoted to Third In Command. Second is a crab.",
            "critical_failure": "He arrives at your house with his dad, his spade and a bucket of the evidence.",
            "effects": {"stress": "-M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
