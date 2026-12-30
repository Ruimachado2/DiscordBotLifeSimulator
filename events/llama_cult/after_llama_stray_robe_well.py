# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_stray_robe [llama_cult/stray_robe.py]: hang_it_on_the_lamp_post on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_stray_robe, when "hang_it_on_the_lamp_post" went well.

EVENT = {
    "id": "after_llama_stray_robe_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_stray_robe",
        "option": "hang_it_on_the_lamp_post",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Robe's Thank-You",
    "description": "You **hung the stray robe on the lamp post** and washed your hands of it. Today a parcel arrives, addressed to 'The Kind Hanger', with a smaller robe folded inside.",
    "options": [
        {
            "label": "Wear it round the house",
            "description": "It is very soft",
            "critical_success": "It's the most comfortable thing you've ever worn. You sleep deeply and wake wise.",
            "success": "A splendid dressing gown. Your shoulders drop by inches.",
            "mild_success": "Lovely, though it smells faintly of hay.",
            "mild_failure": "You're spotted in it at the door and handed a rota.",
            "failure": "It itches in ways a beige thing shouldn't.",
            "critical_failure": "You answer the door in it and a passing neighbour draws conclusions, loudly.",
            "effects": {"health": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Return it politely",
            "description": "One good turn is plenty",
            "critical_success": "They're so moved by your refusal of comfort that they send a jar of very good jam instead.",
            "success": "You hand it back with thanks and part as friends.",
            "mild_success": "They take it, looking a little wounded.",
            "mild_failure": "They think it didn't fit and send a bigger one.",
            "failure": "You return it on your best hanger, which they keep and mind about.",
            "critical_failure": "You post it to the wrong hall, and the right hall is cross about it.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Make it into cushions",
            "description": "Waste not",
            "critical_success": "Two handsome cushions sell at once to an admirer of plain things.",
            "success": "A fine, soft cushion. Sitting down has never been better.",
            "mild_success": "One lumpy cushion with a name label showing.",
            "mild_failure": "You sew it to your own trousers.",
            "failure": "A robed visitor recognises the cushion and goes very quiet.",
            "critical_failure": "The scissors go through the robe and the tablecloth, and the cult arrives to mourn both.",
            "effects": {"intelligence": "+XS", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
