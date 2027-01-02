# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_group_project [adolescence/group_project.py]: make_the_group_do_their_bits on a win (in 2 to 8 days)
# May book:
#   then_rebel_group_project [adolescence/then_rebel_group_project.py]: teach_them_your_methods on a win (in 2 to 8 days)
# --- End of story links ---

# Follows rebel_group_project, when "make_the_group_do_their_bits" went well.

EVENT = {
    "id": "after_rebel_group_project",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rebel_group_project",
        "option": "make_the_group_do_their_bits",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The New Boss",
    "description": "Ever since you **got your history group to do some actual work**, word has spread. A group building a model volcano has turned up at your desk, holding a bag of flour and looking hopeful.",
    "options": [
        {
            "label": "Take charge of the volcano",
            "description": "Jobs for everyone, no passengers",
            "critical_success": "The volcano erupts on cue, in three colours. The teacher calls it the finest eruption of her career.",
            "success": "Everyone does their job and the volcano fizzes beautifully. You hardly do anything.",
            "mild_success": "It erupts, though mostly sideways, into somebody's pencil case.",
            "mild_failure": "The flour person and the glue person fall out. You end up with a sort of volcanic dough.",
            "failure": "Nobody does anything you ask, and the volcano is a wet lump by Friday.",
            "critical_failure": "The volcano goes off early, in your bag. The group says you were in charge, so it's yours.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Teach them your methods",
            "description": "Let one of them be the boss",
            "critical_success": "Your pupil is magnificent. They run the group like a tiny admiral and thank you in front of everyone.",
            "success": "You give three good tips and walk away. It works.",
            "mild_success": "They get the hang of being bossy, though not of being polite.",
            "mild_failure": "Your pupil just shouts 'DO YOUR BIT' at people until they cry a little.",
            "failure": "The group votes your pupil out and blames your training.",
            "critical_failure": "Your pupil takes over your own group of friends and you are left doing their washing-up.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Retire at the top",
            "description": "Say your days of being in charge are over",
            "critical_success": "Your refusal is so dignified that they give you a biscuit just for considering it. Then they manage perfectly well.",
            "success": "They go away, and you have a lovely free lunchtime.",
            "mild_success": "They go away, then come back once to ask what glue is.",
            "mild_failure": "They sulk, and you feel guilty all through maths.",
            "failure": "They tell everyone you only boss people for marks.",
            "critical_failure": "They sign you up anyway, and you find out when the teacher reads your name.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
