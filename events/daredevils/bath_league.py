# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_bathtub_luge [daredevils/bathtub_luge.py]: ride_the_bath_lying_down, add_a_sail on a win (in 6 to 14 days)
# --- End of story links ---

# A while after a good bath run: Norman starts a league.

EVENT = {
    "id": "dare_bath_league",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "after": [
        {
            "event": "dare_bathtub_luge",
            "option": "ride_the_bath_lying_down",
            "outcome": "win",
            "in_days": [6, 14],
        },
        {
            "event": "dare_bathtub_luge",
            "option": "add_a_sail",
            "outcome": "win",
            "in_days": [6, 14],
        },
    ],
    "title": "Norman's Bath League",
    "description": "Norman has been busy since your run down the allotment steps. There are now four baths, a league table on a shed door and a rival allotment with a jacuzzi. 'We need you,' he says, holding a plug.",
    "options": [
        {
            "label": "Ride for the allotment",
            "description": "In the old cast iron.",
            "critical_success": "You go down all forty-one steps in one glorious, noisy ride. The jacuzzi team cry. Norman carves your name on the plug.",
            "success": "A clean run and three points for the allotment. Flasks are raised.",
            "mild_success": "You finish, sideways, for one point.",
            "mild_failure": "You get stuck on step twelve and someone has to rock the bath to free you.",
            "failure": "The jacuzzi overtakes you, bubbling.",
            "critical_failure": "The bath arrives at the bottom without you.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-M"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Coach the newcomers",
            "description": "Lean, stay low, don't scream.",
            "critical_success": "Your pupils take the top three places. A small girl of six does it in a kitchen sink.",
            "success": "Good advice, well taken. Norman makes you Head of Technique.",
            "mild_success": "One of them listens.",
            "mild_failure": "You demonstrate lying down and can't get up.",
            "failure": "You tell them to lean left. It should have been right.",
            "critical_failure": "The whole team goes down at once, in a stack.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+L"},
        },
        {
            "label": "Run the tea and betting table",
            "description": "Small stakes. Biscuits accepted.",
            "critical_success": "You win lots, mostly in custard creams and partly in actual money. Everyone is delighted to lose.",
            "success": "A tidy profit on tea and a very happy crowd.",
            "mild_success": "You make no money and eat the biscuits you started with.",
            "mild_failure": "You back the jacuzzi. Word gets out.",
            "failure": "A wave from the jacuzzi washes away the money.",
            "critical_failure": "The vicar asks to see your betting licence, then keeps the whole tin until you can find one.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S"},
            "critical_failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": -80},
        },
        {
            "label": "Say your bath days are done",
            "description": "Stop before anyone beats you.",
            "critical_success": "Norman holds a minute's silence and retires your bath to a flowerbed, with a plaque.",
            "success": "He understands. You watch from a deckchair, a legend with a biscuit.",
            "mild_success": "He puts you down as 'reserve'.",
            "mild_failure": "He tells the jacuzzi lot you're scared.",
            "failure": "Your replacement is your worst nightmare: enthusiastic.",
            "critical_failure": "They make you stand on the track as a marker flag.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
