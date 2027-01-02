# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_armchair_racing [daredevils/armchair_racing.py]: work_in_the_pit_crew on a loss (in 2 to 8 days)
# May book:
#   then_dare_armchair_racing [daredevils/then_dare_armchair_racing.py]: sew_her_a_new_cover on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_armchair_racing, when "work_in_the_pit_crew" went badly.

EVENT = {
    "id": "after_dare_armchair_racing",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_armchair_racing",
        "option": "work_in_the_pit_crew",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Duchess Wants a Word",
    "description": "Your night in the **armchair racing** pit crew went wrong, and the other racers have not forgotten. A woman in goggles is at the door. The floral armchair called The Duchess is parked behind her, with its engine running.",
    "options": [
        {
            "label": "Spend the weekend fixing her up",
            "description": "Make it right with a screwdriver.",
            "critical_success": "You fix the engine, plump the cushions and add a cup holder. All the racers say you are forgiven and fabulous.",
            "success": "The Duchess purrs. The woman in goggles nods and they like you again.",
            "mild_success": "She runs, with a slight lean to the left. It will do.",
            "mild_failure": "You fix one thing and two others fall off. The goggles lady sighs.",
            "failure": "You get tangled in a spring and have to be freed by the person you were saying sorry to.",
            "critical_failure": "The engine coughs, catches and drives The Duchess into the hedge without anyone on board.",
            "effects": {"social": "+S", "fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Sew her a new cover",
            "description": "Say sorry with flowery cloth.",
            "critical_success": "Your cover is so splendid that three other armchairs ask for one.",
            "success": "The floral cover fits like a dream. The Duchess looks ten years younger.",
            "mild_success": "It fits, mostly, if nobody looks at the back.",
            "mild_failure": "You sew it to your own sleeve twice.",
            "failure": "You use curtain material that someone else was still using.",
            "critical_failure": "The new cover catches in the engine on the first lap and becomes a long floral streamer.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Say you have retired from racing",
            "description": "Give up racing for good.",
            "critical_success": "She shakes your hand very seriously and gives you a little lace mat to remember it by. It's over for good.",
            "success": "She accepts it. You feel lighter as The Duchess chugs away.",
            "mild_success": "She accepts it, but leaves the engine noise on a voice message for you.",
            "mild_failure": "She says nobody retires, they only rest. She will be back.",
            "failure": "Word spreads that you are a quitter. It stings.",
            "critical_failure": "The Duchess will not leave. She sits outside making engine noises until you say sorry to her personally.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
        },
    ],
}
