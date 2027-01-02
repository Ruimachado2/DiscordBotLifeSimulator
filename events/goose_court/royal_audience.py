# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   goose_court_royal_audience [goose_court/royal_audience.py]: any option on a loss (in 2 days)
# May book:
#   goose_court_royal_audience [goose_court/royal_audience.py]: any option on a loss (in 2 days), if its conditions hold
# --- End of story links ---

# The way out: the king hears you after a few days. Good standing opens the
# Bread title, bad standing the plea.

EVENT = {
    "id": "goose_court_royal_audience",
    "title": "An Audience With the King",
    "place": "goose_court",
    "weight": 8,
    "conditions": {"days_away": {"min": 3}},
    "faction": "geese",
    "description": "You're called to the reed throne at first light. The king is wearing his second-best crown, so this is serious.\n\nThe small boat is waiting at the bottom of the steps. Whether you're to get into it, and how you'll be remembered if you do, is up to him.",
    "options": [
        {
            "label": "Ask leave to go home",
            "description": "Plainly, and with your hat off.",
            "critical_success": "The king comes down the steps himself and sees you to the boat. The whole flock flies over you as far as your own street.",
            "success": "He lifts one wing. You may go, and you may come back. It's the second part that counts.",
            "mild_success": "He waves you off while talking to somebody else, but you're home by lunch.",
            "mild_failure": "He says he'll think about it. He's a slow thinker.",
            "failure": "You turn your back on him to look at the boat. Nobody is allowed to do that.",
            "critical_failure": "You ask leave to go. He leaves. You're not sure who's meant to be in charge now.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["left_goose_court"]},
            "failure_followup": {"event": "goose_court_royal_audience", "in_days": 2},
        },
        {
            "label": "Kneel for the Order of the Crust",
            "description": "He's holding a very old baguette.",
            "critical_success": "He taps you on each shoulder, and crumbs fall like snow. You rise as Keeper of the Royal Bread, and forty geese row you home.",
            "success": "'Arise,' honks the herald. You're Keeper of the Royal Bread, and you're home by evening with a sash to prove it.",
            "mild_success": "He misses one shoulder, but it counts. You're Keeper of the Royal Bread, and you're sent home with crumbs in your ears.",
            "mild_failure": "The baguette snaps. It's an omen. They'll try again when they've found another.",
            "failure": "You flinch.",
            "critical_failure": "You say 'ooh, lovely' and take a bite.",
            "conditions": {"rep": {"geese": {"min": 5}}},
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["left_goose_court", "goose_bread_keeper"]},
            "failure_followup": {"event": "goose_court_royal_audience", "in_days": 2},
        },
        {
            "label": "Beg him to be kind",
            "key": "throw_yourself_on_his_mercy",
            "description": "He isn't very kind, but he is soft.",
            "critical_success": "He covers you with a wing. Nobody has seen him do it before. What You Did is forgotten for ever, and you're rowed home.",
            "success": "He sighs through his nose and has the scroll burnt. You're sent home forgiven.",
            "mild_success": "You're forgiven for most of it, and sent home with a list of the rest.",
            "mild_failure": "He'd like you to be specific.",
            "failure": "You land on his foot.",
            "critical_failure": "You throw yourself with such force that the throne goes over. It has been in the family for some time.",
            "conditions": {"rep": {"geese": {"max": -1}}},
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "place": "home",
                "flags": ["left_goose_court", "-wanted_geese"],
                "rep": {"geese": "+3"},
            },
            "failure_followup": {"event": "goose_court_royal_audience", "in_days": 2},
        },
        {
            "label": "Steal the boat",
            "description": "It's right there.",
            "critical_success": "You're across the lake before anyone's awake, and you leave the oars crossed on the jetty. Even the colonel says it was well done.",
            "success": "You row as fast as you can through the reeds and out on to your own road. The geese will have something to say about it.",
            "mild_success": "You make it home, though the boat goes back on its own to tell them.",
            "mild_failure": "It's tied up with a very good knot.",
            "failure": "It only goes in circles. It's trained to.",
            "critical_failure": "You're halfway over when you notice that the oars are geese.",
            "conduct": "shifty",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": 20},
            "sets": {"place": "home", "flags": ["left_goose_court"]},
            "standing": {"success": {"geese": "-2"}, "mild_success": {"geese": "-1"}},
            "failure_followup": {"event": "goose_court_royal_audience", "in_days": 2},
        },
    ],
}
