# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_witch_finds_out [supernatural/witch_finds_out.py]: grow_her_a_new_one on a win (in 5 to 14 days)
# --- End of story links ---

# The replacement marrow goes to the village show.

EVENT = {
    "id": "super_witch_marrow_show",
    "title": "Best in Show",
    "stages": ["adult", "senior"],
    "once": True,
    "conditions": {"flags": ["-witch_powers"]},
    "after": {
        "event": "super_witch_finds_out",
        "option": "grow_her_a_new_one",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "description": "The witch from plot 14 has entered the marrow you grew her in the village show, and she wants you there. 'I've never shown one I didn't curse into shape myself,' she says, not looking at you. She has put both your names on the card.",
    "options": [
        {
            "label": "Stand beside her at the judging",
            "description": "Proud grower.",
            "critical_success": "First prize. She cries one green tear and gives you the rosette to keep, along with a jar of the good chutney.",
            "success": "It wins a highly commended. She holds your arm and tells everyone you're her kind of person.",
            "mild_success": "Third place. 'Third,' she says, fondly, and pats it.",
            "mild_failure": "The judge prods it and she turns him briefly into a newt. You're both asked to wait outside.",
            "failure": "It loses to a turnip in the marrow class. She blames your watering.",
            "critical_failure": "It explodes on the judges' table with enormous force. You were standing beside it, smiling supportively. The vicar survives behind a Victoria sponge. You do not.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "deadly": "Too close to the prize marrow",
        },
        {
            "label": "Polish it first",
            "description": "Presentation counts.",
            "critical_success": "It shines so much the judge checks his teeth in it, and gives it first.",
            "success": "A good rub with a tea towel does it. It takes the prize money and she insists you split it.",
            "mild_success": "It looks very smart, if a bit slippery.",
            "mild_failure": "It slides off the table and is judged from the floor.",
            "failure": "The polish was furniture polish. It's disqualified for smelling of lavender.",
            "critical_failure": "You polish it so hard it goes soft. She goes very quiet.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say it is all her own work",
            "description": "Let her have it.",
            "critical_success": "She knows exactly what you've done. Your plot has the finest year anyone on the allotments can remember.",
            "success": "She wins and waves the rosette at everyone. On the way home she says thank you, quickly, so it barely counts.",
            "mild_success": "She takes the credit without any shame at all.",
            "mild_failure": "She's offended. 'I know whose it is,' she says, and won't speak till teatime.",
            "failure": "The little bird tells the judges who really grew it, and you're both disqualified.",
            "critical_failure": "She thinks you're ashamed of it. Your runner beans turn their backs on you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
