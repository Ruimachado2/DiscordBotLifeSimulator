# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_dad_barbecue_apron [family_chaos/dad_barbecue_apron.py]: salute_the_grill_sergeant on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows family_dad_barbecue_apron, when "salute_the_grill_sergeant" went badly.

EVENT = {
    "id": "after_family_dad_barbecue_apron_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_dad_barbecue_apron",
        "option": "salute_the_grill_sergeant",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Your Army Orders",
    "description": "Ever since that salute to the Grill Sergeant went wrong, Dad has treated you as the lowest rank in his army. A letter arrives, sealed with ketchup: you are **called up for Sunday's army exercise**, a full family barbecue under strict rules.",
    "options": [
        {
            "label": "Report for duty",
            "description": "Turn up on time and do as you're told.",
            "critical_success": "You peel onions so well that Dad wipes away a tear and lets you leave with full honours.",
            "success": "You serve your shift, eat two excellent burgers and leave a free person.",
            "mild_success": "Dad lets you off early, but keeps your name on the reserve list.",
            "mild_failure": "You do your duty and get nothing but a burnt bun and another week of service.",
            "failure": "You drop the burgers during inspection and are sentenced to washing the grill.",
            "critical_failure": "You turn the sausages without permission. Dad declares a court martial and everyone has to stand.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Start a rebellion",
            "key": "stage_a_mutiny",
            "description": "Rally the family against him.",
            "critical_success": "The whole family rises with you. Dad surrenders the apron and, to his own surprise, has a lovely afternoon in a deckchair.",
            "success": "The others join your side and Dad's rule ends over pudding.",
            "mild_success": "You win the right to sit down, which is something.",
            "mild_failure": "Only one guest joins you, and they change sides for a hot dog.",
            "failure": "The rebellion fails. You are put in charge of the bin bags.",
            "critical_failure": "Dad sees it coming, confiscates the coleslaw and keeps you on parade until dusk.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"social": 1},
        },
        {
            "label": "Claim an old war wound",
            "description": "Arrive with a heroic limp and a sling.",
            "critical_success": "Your limp is so moving that Dad awards you the apron's medal and sends you to rest with a full plate.",
            "success": "You're excused all duties and fed where you sit.",
            "mild_success": "Dad is suspicious, but lets you off the carrying.",
            "mild_failure": "You limp on the wrong leg. Dad makes you peel potatoes sitting down.",
            "failure": "Your sling slips off while you reach for a sausage. Extra duties all round.",
            "critical_failure": "Dad is so worried he fusses over you all day with a first aid kit and a very cold bag of peas.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
