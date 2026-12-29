# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   town_fernsby_opening [townsfolk/landlord_sausages.py]: tell_pugh_to_take_it on a win (in 5 to 15 days), if its conditions hold
# --- End of story links ---

# The Dog and Duck may change hands (flag new_landlord).

EVENT = {
    "id": "town_landlord_sells",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 12,
    "conditions": {"flags": ["-new_landlord"]},
    "title": "Last Orders For Pugh",
    "description": "**Landlord Pugh** has had an offer for the Dog and Duck from somebody who wants to sell small expensive sausages. Pugh asks you, over the bar, whether to take it.",
    "options": [
        {
            "label": "Tell Pugh to take it",
            "description": "Go and see the world.",
            "critical_success": "Pugh cries, sells up and leaves you the slate: everything on it is forgiven and some is refunded. Fernsby takes the keys.",
            "success": "Pugh goes to Spain. Fernsby, the new landlord, pulls a decent pint.",
            "mild_success": "Pugh goes. Fernsby arrives with the sausages.",
            "mild_failure": "The buyer pulls out.",
            "failure": "The regulars find out who advised it.",
            "critical_failure": "Pugh sells, and your tab goes with the fittings, doubled.",
            "sets": {"flags": ["new_landlord"]},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Start a campaign to keep Pugh",
            "description": "Banners.",
            "critical_success": "The town turns out, the buyer flees and Pugh names a stool after you, with a free pint on it for good.",
            "success": "Pugh stays. You're a hero with a tankard of your own.",
            "mild_success": "Pugh stays for now.",
            "mild_failure": "Four people come. Two are lost.",
            "failure": "The banner is spelled 'PUGH OUT'.",
            "critical_failure": "The campaign funds go missing and you were holding the tin.",
            "checks": {"social": 1},
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+2"}},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"social": "+L"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Ask for crisps",
            "description": "Stay out of it.",
            "critical_success": "The crisps have a golden ticket in them. Nobody knows from whom.",
            "success": "Salt and vinegar. Peace.",
            "mild_success": "They're soft.",
            "mild_failure": "Pugh asks again, louder.",
            "failure": "There are no crisps and there's much feeling about it.",
            "critical_failure": "You chip a tooth on something in the bag.",
            "money_gained": {"critical_success": "+M"},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
