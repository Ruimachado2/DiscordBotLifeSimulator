# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_colin_on_the_move [family_chaos/colin_on_the_move.py]: put_colin_in_pride_of_place, give_colin_a_little_ceremony on a win (in 5 to 14 days)
# --- End of story links ---

# The Gnome Will

EVENT = {
    "id": "family_gnome_inheritance",
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Gnome Will",
    "description": (
        "Great-Uncle Harold has died and left you one thing in his will: a garden gnome called Colin. The rest of the family got the house, the car and the good teaspoons.\n\nColin looks very pleased with himself. The solicitor says there is a note stuck to his hat, but it just says 'look after Colin'."
    ),
    "options": [
        {
            "label": "Put Colin in pride of place",
            "description": "Front garden. By the gate.",
            "critical_success": "Colin looks so splendid that the neighbours take photos and the garden club gives you a rosette for 'best ornament'. You feel Harold smiling.",
            "success": "Colin guards the gate with dignity. Passers-by wave at him, and you feel a quiet warmth.",
            "mild_success": "Colin looks nice, though a bird adopts his hat as a toilet.",
            "mild_failure": "Colin is stolen by a teenager for a dare, and is found a week later in a bus shelter.",
            "failure": "Colin leans over in the wind and chips his nose. He looks even more pleased with himself than before.",
            "critical_failure": "Colin is carried off by a very organised group of geese, and is never seen again. The geese leave a polite note.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Look for hidden treasure inside him",
            "description": "There is always a hidden something.",
            "critical_success": "You find a small tin inside Colin with a handwritten recipe for Harold's famous jam and a ten-pound note. It is perfect.",
            "success": "Colin is hollow and contains a spare key, a button and a very old toffee. Harold was clearly a man of mystery.",
            "mild_success": "Inside Colin you find a mouse's nest. It is empty, thank goodness.",
            "mild_failure": "You find nothing but gravel and a sad feeling.",
            "failure": "You drop Colin on the patio and he breaks into three pieces. The solicitor will not be happy.",
            "critical_failure": "Colin shatters, and a long-dead hornet's nest falls out. Nothing happens, but you feel terrible for weeks.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Swap Colin with a cousin's gnome",
            "conduct": "shifty",
            "description": "They got the car, after all.",
            "critical_success": "Your cousin's gnome is a rare limited edition worth quite a lot. The family never finds out and you feel like a legend.",
            "success": "The swap goes unnoticed. Your cousin's gnome is slightly nicer, and you feel only a little bit guilty.",
            "mild_success": "Your cousin spots the swap but just laughs. You keep Colin anyway.",
            "mild_failure": "The swap is noticed and the gnomes are angrily sent back.",
            "failure": "Your cousin tells the whole family you swapped a gnome at a funeral. It is a long Christmas.",
            "critical_failure": "The swap is caught on the doorbell camera and played at Harold's wake. The vicar is very polite about it.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "-XS"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "home_gnome_uprising"}]},
                    "success": "After the business on your lawn you do not take chances with gnomes. You give Colin a full speech and a cushion. He seems satisfied.",
                    "failure": "You're halfway through when you remember sixty gnomes on your lawn, and forget what you were saying. Colin watches, smug as ever.",
                }
            ],
            "label": "Give Colin a little ceremony",
            "description": "A proper welcome into the family.",
            "critical_success": "Everyone attends, with tea and cake, and a speech about Harold. Colin gets a tiny black armband. It is a wonderfully warm afternoon.",
            "success": "You say a few words about Harold and the family clink mugs of tea. Colin gets a cushion.",
            "mild_success": "The ceremony is short and sweet. A gnome sits quietly and nobody quite knows what to do with their hands.",
            "mild_failure": "Half the family gets the date wrong and the other half brings the wrong cake.",
            "failure": "The ceremony turns into a row about who got the teaspoons. Colin watches, smug as ever.",
            "critical_failure": "The row ends with two uncles throwing scones. Colin is hit twice and the cake once.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
