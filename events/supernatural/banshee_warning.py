# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_banshee_bin_day [supernatural/banshee_bin_day.py]: invite_her_in_for_tea on a win (in 5 to 18 days)
# --- End of story links ---

# The banshee you gave tea to returns the favour.

EVENT = {
    "id": "super_banshee_warning",
    "faction": "neighbours",
    "title": "She's Wailing Your Name",
    "stages": ["adult", "senior"],
    "once": True,
    "after": {
        "event": "super_banshee_bin_day",
        "option": "invite_her_in_for_tea",
        "outcome": "win",
        "in_days": [5, 18],
    },
    "description": "Six in the morning, and the banshee from next door is wailing again. It isn't about bins. It's about you. 'Sorry, love,' she says, between verses. 'I don't normally say, but you did give me the good biscuits. Something's going to happen today. Might be big. Might be the boiler.'",
    "options": [
        {
            "label": "Check everything twice",
            "description": "Boiler, stairs, toaster.",
            "critical_success": "You find a gas leak, a loose stair and a forgotten winning scratch card. She takes a bow over the fence.",
            "success": "You find the worn kettle cable before it finds you.",
            "mild_success": "Nothing turns up, but you feel very thorough.",
            "mild_failure": "You check the boiler so hard it stops working.",
            "failure": "You miss the one thing, which was the shelf.",
            "critical_failure": "You check the loft ladder. That was the thing.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+M", "stress": "-M"},
            "failure_effects": {"health": -15, "stress": "+XS"},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Stay in bed all day",
            "description": "Nothing happens to people in bed.",
            "critical_success": "At noon a bathtub comes through the ceiling of the room you'd normally be in. You read your book.",
            "success": "A quiet day under the covers. Whatever it was goes to someone else.",
            "mild_success": "Dull, but you're in one piece.",
            "mild_failure": "You get cramp. Possibly that was it.",
            "failure": "The bed collapses.",
            "critical_failure": "You doze off with toast under the grill.",
            "checks": {"happiness": 1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Carry on as normal",
            "key": "carry_on_and_dare_it",
            "description": "You've got things to do.",
            "critical_success": "The big thing turns out to be good: an old debt repaid, in cash, on the pavement. She wails with embarrassment.",
            "success": "The big thing is a surprise parcel. She admits she sometimes can't tell if a warning is good or bad.",
            "mild_success": "The big thing is rain.",
            "mild_failure": "A flowerpot only just misses you.",
            "failure": "It was the flowerpot, and it didn't miss.",
            "critical_failure": "It was the boiler. All of the boiler.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": -20},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ask her round and wait for it together",
            "description": "Put the good biscuits out again.",
            "critical_success": "You wait all day, talking. At dusk she checks her notes: it was a friend you were going to make, and it was her.",
            "success": "Whatever it was sees two of you and changes its mind.",
            "mild_success": "A long day of tea. Nothing happens, loudly.",
            "mild_failure": "She can't stop laughing, and a giggling banshee breaks cups.",
            "failure": "She starts talking about the lighthouse again.",
            "critical_failure": "The big thing was her staying for the week.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
