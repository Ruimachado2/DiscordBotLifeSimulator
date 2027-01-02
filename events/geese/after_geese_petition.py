# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_petition [geese/petition.py]: read_all_forty_pages_first on a win (in 2 to 8 days)
# May book:
#   then_geese_petition [geese/then_geese_petition.py]: proofread_it_properly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_petition, when "read_all_forty_pages_first" went well.

EVENT = {
    "id": "after_geese_petition",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_petition",
        "option": "read_all_forty_pages_first",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Proofreader",
    "description": "The geese saw you actually reading their petition. Now one has turned up with **a second draft, sixty pages long**, and wants your professional opinion.",
    "options": [
        {
            "label": "Proofread it properly",
            "description": "Red pen at the ready.",
            "critical_success": "Your corrections are so fine that the petition passes first time and they toast your name.",
            "success": "A much better document. The goose is very pleased.",
            "mild_success": "You tidy up the first half and wish it luck with the rest.",
            "mild_failure": "You correct a word that was spelt that way on purpose.",
            "failure": "Your red ink runs and the pages look injured.",
            "critical_failure": "You delete the central demand by mistake and they only find out at the town hall.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Charge by the page",
            "description": "Skill has a price.",
            "critical_success": "They pay handsomely in coins from somewhere and ask you back.",
            "success": "They pay a fair price without complaining.",
            "mild_success": "They pay for half the pages and say they'll think about the rest.",
            "mild_failure": "They pay entirely in pondweed chutney.",
            "failure": "They proofread your invoice and find errors.",
            "critical_failure": "They start a petition about your prices, and it is very well read.",
            "effects": {"happiness": "+S", "money": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Say it's perfect",
            "description": "Without opening it.",
            "critical_success": "It really is perfect. You are praised for your sharp eye and given a sprig of honour.",
            "success": "The goose leaves happy.",
            "mild_success": "The goose leaves happy, but asks which part you liked best.",
            "mild_failure": "It asks about page fifty-one and you guess wrong.",
            "failure": "There was a mistake on page two, put there to test you. You missed it.",
            "critical_failure": "It gets printed with 'bread' spelt 'beard', and it says that you checked it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "shifty",
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
    ],
}
