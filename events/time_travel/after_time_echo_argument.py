# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_echo_argument [time_travel/time_echo_argument.py]: listen_for_the_next_bit on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_echo_argument, when "listen_for_the_next_bit" went well.

EVENT = {
    "id": "after_time_echo_argument",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_echo_argument",
        "option": "listen_for_the_next_bit",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Wall Is Listening",
    "description": "Not long after **you put your ear to the wall and heard tomorrow**, you're grumbling about the washing-up yourself, and suddenly go quiet. Somebody is listening through the wall. You know exactly who.",
    "options": [
        {
            "label": "Give yourself a good tip",
            "description": "You remember how useful it was.",
            "critical_success": "Your advice is so wise that your luck turns at once and you find money you'd forgotten about.",
            "success": "You pass on something useful and feel very tidy about time.",
            "mild_success": "You manage half a tip before the kettle boils.",
            "mild_failure": "You mumble, and hear your past self fail to catch it.",
            "failure": "You give a tip about the wrong day.",
            "critical_failure": "You give such bad advice that you immediately remember following it.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Say something nice",
            "description": "Past-you could use it.",
            "critical_success": "You hear a small sniff through the wall, and feel warm all week. So does last week.",
            "success": "You tell yourself you're doing fine. It helps.",
            "mild_success": "It comes out a bit stiff, but kindly meant.",
            "mild_failure": "You try, and end up mentioning your haircut.",
            "failure": "Past-you takes it as sarcasm.",
            "critical_failure": "You and past-you argue about how you said it, in both directions, until a neighbour bangs on the ceiling.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
            "conduct": "kind",
        },
        {
            "label": "Make spooky noises",
            "description": "You've earned a bit of fun.",
            "critical_success": "You remember being terrified, and it's the funniest thing you've ever done twice.",
            "success": "A fine 'woooo'. Somebody yelps through the wall.",
            "mild_success": "Your ghost noise sounds like a pigeon.",
            "mild_failure": "You now remember that the noise kept you up all night.",
            "failure": "You frighten yourself in the mirror.",
            "critical_failure": "You remember hiding under the duvet all evening, and realise you still haven't done the washing-up.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
        },
    ],
}
