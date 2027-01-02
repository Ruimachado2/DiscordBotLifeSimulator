# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_living_gnome [village_fete/living_gnome.py]: give_it_some_personality on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fete_living_gnome, when "give_it_some_personality" went well.

EVENT = {
    "id": "after_fete_living_gnome",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fete_living_gnome",
        "option": "give_it_some_personality",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"form": "human"},
    "title": "Spotted by a Garden Centre",
    "description": "**Your performance as a gnome** at the village fete did not go unnoticed. The manager of the garden centre would like you to model the spring range, and he's brought a selection of tiny wheelbarrows.",
    "options": [
        {
            "label": "Model the range",
            "description": "Hold still, professionally.",
            "critical_success": "The catalogue sells out and you get a fee, a share of the sales and a birdbath.",
            "success": "You hold a tiny spade with great feeling and get paid.",
            "mild_success": "You manage most of the poses.",
            "mild_failure": "You sneeze in every photo but one.",
            "failure": "Somebody buys you and is upset to be told no.",
            "critical_failure": "A customer paints you while you're holding still, in a nice durable green.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15, "health": "-XS"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Demand star treatment",
            "key": "demand_a_star_s_terms",
            "description": "A trailer, or at least a shed.",
            "critical_success": "He agrees to everything and throws in your own shed with cushions.",
            "success": "You get a fair raise and a folding chair.",
            "mild_success": "You get a rule about free biscuits written into your contract.",
            "mild_failure": "He offers the job to a plastic heron.",
            "failure": "He laughs so hard he has to sit in a plant pot.",
            "critical_failure": "You storm out, trip over a hose and take down the whole water feature, at your expense.",
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Stop being a gnome",
            "key": "leave_gnoming_behind",
            "description": "It was a one-off.",
            "critical_success": "Your dignity is so impressive that he gives you vouchers just for listening.",
            "success": "You say no and get a free packet of seeds.",
            "mild_success": "You say no, then wonder about it in bed.",
            "mild_failure": "He leaves a tiny wheelbarrow behind, so that you'll notice.",
            "failure": "He keeps turning up with hats.",
            "critical_failure": "He puts your fete photo on the poster anyway, very large, with your nose enlarged.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
