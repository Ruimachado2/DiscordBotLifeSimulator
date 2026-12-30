# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_wobbly_manhole [freak_accidents/wobbly_manhole.py]: keep_spinning_and_make_it_a_dance on a loss (in 2 to 8 days)
# May book:
#   then_freak_wobbly_manhole [freak_accidents/then_freak_wobbly_manhole.py]: write_back on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_wobbly_manhole, when "keep_spinning_and_make_it_a_dance" went badly.

EVENT = {
    "id": "after_freak_wobbly_manhole",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_wobbly_manhole",
        "option": "keep_spinning_and_make_it_a_dance",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "A Note From Below",
    "description": "Your **dance on the spinning manhole cover** ended badly. A damp note has since been pushed up through the gap. It says: LIKED THE MUSIC. DID NOT LIKE THE ENDING.",
    "options": [
        {
            "label": "Dance it again properly",
            "description": "Give it an ending.",
            "critical_success": "You finish on one knee, perfectly. From below comes slow, deep applause and a shiny old coin.",
            "success": "A clean finish. There is a contented sigh from underneath.",
            "mild_success": "A wobbly finish. The sigh is polite.",
            "mild_failure": "You lose the beat. So does whatever is down there, and it is cross.",
            "failure": "You trip on the last step and feel very judged.",
            "critical_failure": "The cover takes off your shoe and does not return it.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write back",
            "description": "Be courteous.",
            "critical_success": "A long, warm correspondence begins. It signs off 'your greatest fan'.",
            "success": "You swap a few pleasant notes.",
            "mild_success": "It replies with a single tick.",
            "mild_failure": "It corrects your spelling.",
            "failure": "Your note comes back unopened and wet.",
            "critical_failure": "It replies at length, at night, through your plughole.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Put a traffic cone on it",
            "description": "End of conversation.",
            "critical_success": "The cone fits perfectly. The council, passing, thanks you for your initiative.",
            "success": "Job done. The high street is quiet.",
            "mild_success": "The cone wobbles now and then.",
            "mild_failure": "The cone is pushed off with some force.",
            "failure": "The cone goes down and does not come back.",
            "critical_failure": "The cone is returned by post, with a disappointed note.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
