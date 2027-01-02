# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_form_for_forms [bureaucracy/form_for_forms.py]: forge_form_9_on_a_napkin on a loss (in 2 to 8 days)
# May book:
#   then_admin_form_for_forms [bureaucracy/then_admin_form_for_forms.py]: plead_for_napkins on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows admin_form_for_forms, when "forge_form_9_on_a_napkin" went badly.

EVENT = {
    "id": "after_admin_form_for_forms",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_form_for_forms",
        "option": "forge_form_9_on_a_napkin",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Napkin File",
    "description": "Your **napkin version of Form 9** got you into trouble. A letter now invites you to explain yourself to the Sub-Committee for Stationery Offences. Bring the right kind of pen.",
    "options": [
        {
            "label": "Plead for napkins",
            "description": "A speech in defence of the humble paper napkin",
            "critical_success": "The committee rise to their feet. Napkins are declared a lawful paper and your name is cleared with honour.",
            "success": "They're persuaded and let you off with a kindly nod.",
            "mild_success": "You're let off, on condition you never fold anything again.",
            "mild_failure": "You sneeze all over the evidence and ruin your speech.",
            "failure": "They rule against you and against soup.",
            "critical_failure": "You are sentenced to file napkins until the drawer is full, and to pay for the drawer.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"council": "+1"},
                "failure": {"council": "-1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Offer to do some filing",
            "description": "Make it up to them",
            "critical_success": "You're so good that the committee forgets why you came and sends you home with a cake.",
            "success": "An afternoon of tidy folders and all is forgiven.",
            "mild_success": "It's forgiven, though you have paper cuts to show for it.",
            "mild_failure": "You file everything under N, for napkin.",
            "failure": "A cabinet falls on your toe.",
            "critical_failure": "You shred the original Form 9 and everyone goes very quiet.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": 20},
            "conduct": "kind",
            "standing": {
                "critical_success": {"council": "+1"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-2"},
            },
        },
        {
            "label": "Send a lookalike napkin instead",
            "description": "It can answer for itself",
            "critical_success": "The committee question the napkin for an hour, find it innocent and close the case.",
            "success": "In the confusion the file goes missing.",
            "mild_success": "They stop for a break, puzzled, and never quite start again.",
            "mild_failure": "The napkin is found guilty and so are you.",
            "failure": "Someone wipes their mouth with your stand-in.",
            "critical_failure": "They fine you for using a napkin to pretend to be a person.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
