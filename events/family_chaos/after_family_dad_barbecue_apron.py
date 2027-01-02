# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_dad_barbecue_apron [family_chaos/dad_barbecue_apron.py]: salute_the_grill_sergeant on a win (in 2 to 8 days)
# May book:
#   then_family_dad_barbecue_apron [family_chaos/then_family_dad_barbecue_apron.py]: ask_for_a_shot_at_the_grill on a win (in 2 to 8 days)
# --- End of story links ---

# Follows family_dad_barbecue_apron, when "salute_the_grill_sergeant" went well.

EVENT = {
    "id": "after_family_dad_barbecue_apron",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_dad_barbecue_apron",
        "option": "salute_the_grill_sergeant",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Promoted to Corporal",
    "description": "Your **salute to the Grill Sergeant** went straight to Dad's heart. He has made you a paper hat with a stripe on it. 'Corporal,' he says, 'we have a family cook-out to plan.'",
    "options": [
        {
            "label": "Run the operation",
            "description": "Clipboard and all.",
            "critical_success": "The cook-out runs like a parade. Dad awards you the apron medal for one whole day.",
            "success": "Everyone is fed on time. Dad is bursting with pride.",
            "mild_success": "The buns arrive after the burgers, but morale is high.",
            "mild_failure": "You issue orders and nobody takes them.",
            "failure": "You forget the buns entirely and Dad demotes you.",
            "critical_failure": "The troops rebel over the coleslaw and you are left guarding an empty table.",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Ask for a go on the grill",
            "key": "ask_for_a_shot_at_the_grill",
            "description": "Earn your tongs.",
            "critical_success": "Your first burger is perfect. Dad is silent for a long time, then shakes your hand.",
            "success": "You cook a fine round under close supervision.",
            "mild_success": "Half are good. Dad eats the other half out of loyalty.",
            "mild_failure": "You flip one onto Dad's shoe.",
            "failure": "You burn your thumb and the onions.",
            "critical_failure": "A tea towel catches fire and Dad puts it out with the lemonade.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": -15},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Leave the army",
            "key": "resign_your_commission",
            "description": "Hand back the hat.",
            "critical_success": "Dad understands, lets you leave with honour and gives you a plate piled high.",
            "success": "He takes the hat back solemnly and you enjoy your afternoon.",
            "mild_success": "He accepts, with a long speech.",
            "mild_failure": "He will not accept it and hides the hat in your shoe.",
            "failure": "He is hurt and salutes you very slowly.",
            "critical_failure": "You are declared a runaway soldier and get the sausage that fell on the patio.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
