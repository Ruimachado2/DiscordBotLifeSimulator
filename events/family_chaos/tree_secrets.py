# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_peg_exhibit [family_chaos/peg_exhibit.py]: track_down_her_hidden_pie_hoard on a win (in 5 to 12 days)
# --- End of story links ---

# The Family Tree

EVENT = {
    "id": "family_tree_secrets",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Family Tree",
    "description": (
        "You've been researching your family tree. It turns out your "
        "great-great-great-grandmother was Peg 'The Pie' Hargreaves, the "
        "most notorious pie thief in the history of the county.\n\n"
        "The local museum has a whole room about her. There's a wanted "
        "poster. She looks exactly like you, but with a pie."
    ),
    "options": [
        {
            "label": "Visit the museum",
            "description": "Meet your ancestor, in a glass case.",
            "critical_success": "The museum staff are thrilled and make you guest of honour. You cut a ribbon with a pie slice. The local paper covers it.",
            "success": "The museum gives you a tour and a free tote bag. You feel strangely proud.",
            "mild_success": "The museum is nice, but the guard follows you around in case you steal a pie.",
            "mild_failure": "Everyone recognises you from the poster. A school group screams.",
            "failure": "You're asked to leave after a pie goes missing from the café. It wasn't you, but they don't believe you.",
            "critical_failure": "The museum's curator puts you in the exhibition as a 'living descendant'. You're there all weekend, behind a rope.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Find her hidden pie store",
            "key": "track_down_her_hidden_pie_hoard",
            "description": "Legend says it's in the old mill.",
            "critical_success": "You find the secret store. The pies are as hard as stone now, but the tin they're in is worth a fortune, and a collector pays every penny of it.",
            "success": "You find an old tin of coins under the mill floor, labelled 'PIE MONEY'. Peg would be proud.",
            "mild_success": "You find one ancient pie. You don't eat it. You put it on the mantelpiece as a family heirloom.",
            "mild_failure": "You dig all day and find a bicycle and a lot of mud.",
            "failure": "The old mill floor gives way. You land in the millpond, with a lot of rats.",
            "critical_failure": "You find her pie store, try one of Peg's two-hundred-year-old pies, and finally understand why she was so feared.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "critical_success_effects": {"money": 1200},
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Ate one of their ancestor's two-hundred-year-old stolen pies",
        },
        {
            "label": "Tell the whole family",
            "description": "At Sunday dinner. Over pie.",
            "critical_success": "The family loves it. Grandma reveals she's kept Peg's rolling pin all along. A new family tradition is born.",
            "success": "Everyone's delighted. Your uncle orders T-shirts saying 'PIE THIEF AND PROUD'.",
            "mild_success": "Most of the family thinks it's funny. Aunt Sheila says she 'always knew'.",
            "mild_failure": "Your auntie, who makes the pies, is very embarrassed and stops making them 'until this blows over'.",
            "failure": "The family argues all afternoon about whose side Peg came from. Nobody gets any pudding.",
            "critical_failure": "It turns out the other side of the family comes from the baker Peg robbed. Christmas is cancelled.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Keep it a secret",
            "description": "Some family secrets are best left alone.",
            "critical_success": "You keep the secret and quietly enjoy it every time you eat a pie. A private joy, just for you.",
            "success": "Nobody ever knows. You feel a little thrill whenever you pass a bakery.",
            "mild_success": "You keep it quiet, but you do buy a lot more pies now.",
            "mild_failure": "Your cousin finds your research notes and tells everyone anyway.",
            "failure": "You start dreaming of pies every night. You wake up with crumbs on your pillow and no idea how.",
            "critical_failure": "You sleepwalk to the bakery and are caught with a pie. History repeats itself.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
        },
    ],
}
