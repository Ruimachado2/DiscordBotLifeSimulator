# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_mug_civilisation [home_life/mug_civilisation.py]: give_them_independence_and_a_windowsill on a win (in 6 to 15 days)
# --- End of story links ---

# Part three of the forgotten mug: the windowsill nation sends an ambassador.

EVENT = {
    "id": "home_mug_embassy",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Ambassador From the Windowsill",
    "description": "The nation on your windowsill, independent since you let it go, has sent an ambassador. It arrives on a teaspoon carried by six bearers. There is a treaty to discuss, and something about an argument over a border with a yoghurt pot.",
    "after": {
        "event": "home_mug_civilisation",
        "option": "give_them_independence_and_a_windowsill",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "once": True,
    "options": [
        {
            "label": "Sign a trade deal",
            "description": "Crumbs for tiny goods.",
            "critical_success": "Their master jewellers pay in gold dust. To people so small, you are unbelievably generous.",
            "success": "Crumbs go one way and tiny, excellent cheeses come the other. You sell the cheeses.",
            "mild_success": "A small deal. You get one cheese. It's a very good one.",
            "mild_failure": "You can't read the small print. It is very small print.",
            "failure": "You've agreed to supply a whole loaf daily.",
            "critical_failure": "You've signed over the windowsill, the sill below and visiting rights to your toothbrush.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Send in the yoghurt-pot peacekeepers",
            "description": "That's you. You're the peacekeeper.",
            "critical_success": "You move the yoghurt pot an inch. They declare a century of peace and name a bank holiday after your thumb.",
            "success": "You rinse the pot and recycle it. The war is over. There is a parade.",
            "mild_success": "Peace, mostly. A few of them still fire rice grains.",
            "mild_failure": "Both sides now blame you. It's traditional.",
            "failure": "You knock the lot over while reaching. They are not very friendly with you now.",
            "critical_failure": "The yoghurt pot had its own civilisation. You are now at war with two.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Open the window and wish them well",
            "description": "Every nation must find its own way.",
            "critical_success": "They sail off on a leaf, leaving you their entire treasury as 'back rent'.",
            "success": "They emigrate to the window box, waving. You have your windowsill and a warm feeling.",
            "mild_success": "Most of them go. A few stay for the view.",
            "mild_failure": "A gust blows the ambassador back in your tea.",
            "failure": "They take it as an eviction and write you a tiny, hurtful song.",
            "critical_failure": "They march back in through the letterbox with allies: the ants.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
    ],
}
