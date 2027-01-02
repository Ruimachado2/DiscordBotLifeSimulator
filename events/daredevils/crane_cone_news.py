# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_crane_climb [daredevils/crane_climb.py]: climb_to_the_very_top, climb_just_to_the_cab on a win (in 3 to 9 days)
# --- End of story links ---

# Days after the cone went up the crane: it is still there.

EVENT = {
    "id": "daredevil_cone_on_the_news",
    "title": "The Cone Is Still Up There",
    "stages": ["teen", "young_adult"],
    "once": True,
    "after": [
        {
            "event": "dare_crane_climb",
            "option": "climb_to_the_very_top",
            "outcome": "win",
            "in_days": [3, 9],
        },
        {
            "event": "dare_crane_climb",
            "option": "climb_just_to_the_cab",
            "outcome": "win",
            "in_days": [3, 9],
        },
    ],
    "description": "Your traffic cone is still on the crane. The local paper has given it a name, Colin, and the builders refuse to move him. A reporter wants to know who put him there. There is a reward, and also, possibly, a fine.",
    "options": [
        {
            "label": "Own up and take a bow",
            "conduct": "honest",
            "description": "History should be credited.",
            "critical_success": "The builders make you an honorary crane person and the paper prints your photo in a hard hat. Colin gets a plaque with your name on.",
            "success": "You own up. The town cheers, the builders grumble and somebody buys you chips.",
            "mild_success": "You own up to a small, polite crowd. One of them is your mum.",
            "mild_failure": "The fine arrives before the reward does.",
            "failure": "Nobody believes you. Three other people have already claimed Colin.",
            "critical_failure": "You own up live on the radio. So does the security guard, about you.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Stay anonymous and enjoy it",
            "description": "A legend needs no name.",
            "critical_success": "You overhear your own story on the bus, with extra wolves. Perfect.",
            "success": "You say nothing and smile every time you pass the crane.",
            "mild_success": "You manage two days before telling one person.",
            "mild_failure": "Someone else claims it and gets the chips.",
            "failure": "Your mates give the secret away, loudly, outside the police station.",
            "critical_failure": "The paper prints a photo of you and calls it a mystery. It is not a mystery to your mum.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sell Colin T-shirts",
            "description": "Sell them while people still care.",
            "critical_success": "Sold out by lunch, then sold out again by tea. Even the security guard buys one, in a large, and you go home with pockets full of money.",
            "success": "A tidy little pile of coins and a town full of small orange cones.",
            "mild_success": "You sell six, and wear the other fourteen.",
            "mild_failure": "The cones are printed green. Nobody understands.",
            "failure": "The council asks to see your trading licence.",
            "critical_failure": "The crane driver asks for a share of the money.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 300},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+XS"},
            "standing": {"failure": {"council": "-1"}},
        },
        {
            "label": "Say you've never seen a cone",
            "conduct": "shifty",
            "description": "Deny everything, including cones.",
            "critical_success": "You're so convincing that you doubt it yourself.",
            "success": "Nobody asks any more. Colin remains a mystery.",
            "mild_success": "You get away with it, though you flinch at roadworks.",
            "mild_failure": "Your face goes the colour of Colin.",
            "failure": "You're still holding the receipt for a cone.",
            "critical_failure": "You walk home past the roadworks and every cone turns to look.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
