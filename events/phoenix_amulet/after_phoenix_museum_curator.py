# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   phoenix_museum_curator [phoenix_amulet/phoenix_museum_curator.py]: say_you_ve_never_heard_of_any_amulet on a win (in 2 to 8 days)
# --- End of story links ---

# Follows phoenix_museum_curator, when "say_you_ve_never_heard_of_any_amulet" went well.

EVENT = {
    "id": "after_phoenix_museum_curator",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "phoenix_museum_curator",
        "option": "say_you_ve_never_heard_of_any_amulet",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["item_phoenix_amulet"]},
    "title": "Wanted: A Stand-In",
    "description": "You told the man from the City Museum you'd never heard of any amulet, and off he went. Now a letter asks a favour: could you help make **a good fake for the empty case**?",
    "options": [
        {
            "label": "Make a fine copy",
            "key": "craft_a_fine_replica",
            "description": "Foil, glue and a brooch",
            "critical_success": "It's magnificent. The museum pays a handsome fee and never mentions amulets to you again.",
            "success": "A very fair copy. They're delighted.",
            "mild_success": "It passes, from across the room.",
            "mild_failure": "It looks like a jam tart.",
            "failure": "You glue it to your own sleeve.",
            "critical_failure": "It's so bad that he returns to ask how you know what the real one looks like.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "mild_success": "+XS"},
        },
        {
            "label": "Send a potato in a sock",
            "description": "Art is about belief",
            "critical_success": "Critics love it and say it is about loss. Twice as many people visit and you're invited to tea.",
            "success": "They put it up, with a straight face.",
            "mild_success": "They put it up behind a plant.",
            "mild_failure": "He sends it back, unsprouted, with a note.",
            "failure": "It sprouts in the case.",
            "critical_failure": "The potato is examined, found to be a potato, and you're billed for the expert.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write back to say no",
            "description": "Stay well out of it",
            "critical_success": "He replies with a voucher for the museum café and a promise to stop writing.",
            "success": "That's the last you hear.",
            "mild_success": "He accepts, but you can tell he has questions.",
            "mild_failure": "He writes again, to ask why not.",
            "failure": "He calls round to hear it in person.",
            "critical_failure": "He sets up a camp chair across the road to think it over.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
    ],
}
