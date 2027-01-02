# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_bus_strike_day [public_transport/bus_strike_day.py]: take_biscuits_to_the_picket_line on a win (in 6 to 14 days)
# --- End of story links ---

# The Depot Asks for You

EVENT = {
    "id": "bus_depot_biscuits",
    "after": {
        "event": "bus_bus_strike_day",
        "option": "take_biscuits_to_the_picket_line",
        "outcome": "win",
        "in_days": [6, 14],
    },
    "once": True,
    "title": "The Depot Asks for You",
    "description": "There's a new dispute at the bus depot, about who sits nearest the radiator. Both sides have refused all mediators except one: the person with the biscuits.\n\nThat's you. You're expected at ten.",
    "options": [
        {
            "label": "Bring a bigger tin",
            "description": "Go with what works.",
            "critical_success": "The tin is so magnificent that both sides forget what a radiator is. The council sends a letter of thanks.",
            "success": "It's all agreed by mid-morning. The drivers collect some money and give you something for your time.",
            "mild_success": "They settle it, apart from Thursdays.",
            "mild_failure": "Somebody takes three and the talks start again.",
            "failure": "The tin is mostly shortbread. People walk out.",
            "critical_failure": "The tin is empty. You and your excuses are shown the door.",
            "effects": {"happiness": "+M", "money": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Draw up a radiator rota",
            "description": "Fairness, in coloured pens.",
            "critical_success": "Your rota is framed and copied to every depot in the county.",
            "success": "Everyone signs. Even the one who never signs anything.",
            "mild_success": "It works until somebody swaps.",
            "mild_failure": "Nobody can read your colours.",
            "failure": "You've left out the night shift, who have views.",
            "critical_failure": "Your rota puts one man by the radiator for ever. You did not notice. They did.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "difficulty": "hard",
        },
        {
            "label": "Tell them to buy a second radiator",
            "description": "And go home.",
            "critical_success": "Nobody had thought of it. They weep, install it and name it after you.",
            "success": "A stunned silence, then agreement. You're home by half past ten.",
            "mild_success": "They agree, then argue about where the second one goes.",
            "mild_failure": "The depot manager wants to know who's paying, and looks at you.",
            "failure": "Both sides unite, against you.",
            "critical_failure": "The buses stop for a week. There's a placard with your face on it.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "difficulty": "easy",
        },
    ],
}
