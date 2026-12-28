# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_battle [street_war/war_battle.py]: any option (next day)
# May book:
#   war_aliens_win [street_war/war_aliens_win.py]: declare_victory_for_the_aliens on a win (next day)
#   war_peace_party [street_war/war_peace_party.py]: propose_a_treaty, refer_it_all_to_council_mediation on a win (next day)
#   war_standoff [street_war/war_standoff.py]: any option on a loss (next day)
#   war_street_wins [street_war/war_street_wins.py]: declare_victory_for_the_street on a win (next day)
# --- End of story links ---

# The Street War, part eight (after war_battle): the morning after. A success
# leads to the ending that fits the option (war_peace_party, war_street_wins,
# war_aliens_win); a failure always ends in war_standoff.

EVENT = {
    "id": "war_aftermath",
    "title": "The Morning After",
    "description": (
        "There are gnomes in the trees, bunting on the roof of the bus shelter and, "
        "somewhere, a very upset tea urn. The saucer hovers above number 9, looking "
        "slightly bashed. Mr Pemberton is sitting on a bin, eating a biscuit and staring "
        "into the distance.\n\n"
        "A woman with a lanyard and three clipboards walks up the middle of the road. "
        "'Right,' she says. 'Planning. Who's in charge?' Everyone points at you."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Propose a treaty",
            "description": "A nice, boring document, signed by everybody, with a lot of subsections.",
            "critical_success": "The treaty has forty-one clauses and a map. Both sides sign it, and cry. The planning officer stamps it three times. It's the finest treaty ever written in a lounge.",
            "success": "The treaty is signed. It has a section on bins, a section on hedges and one on beams, and everyone feels better.",
            "mild_success": "The treaty is signed, though there's an argument about the font. It's good enough.",
            "mild_failure": "The treaty is rejected on a technicality, then another, then a third. It's a very small number of technicalities, but they're very big.",
            "failure": "The treaty is torn up by both sides. It had a typo. It was the one word that mattered.",
            "critical_failure": "Both sides agree on only one thing: your treaty is awful. They sign a joint statement. It's about you.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "war_peace_party", "in_days": 1},
            "failure_followup": {"event": "war_standoff", "in_days": 1},
        },
        {
            "label": "Refer it all to council mediation",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "toaster_grudge",
                        ],
                    },
                    "mild_failure": "The mediator is distracted by a toaster heckling from your window.",
                },
            ],
            "description": "Somewhere there's a form. And a room with a beige carpet.",
            "critical_success": "The mediator turns out to be a legend. Within an hour, both sides are laughing, and Znarf is learning to knit.",
            "success": "The mediator is calm, firm and in possession of a very large biscuit tin. Both sides agree to peace, by tea time.",
            "mild_success": "The mediator is stern, tired and underpaid. Both sides agree to peace, just to leave.",
            "mild_failure": "The mediator is late, and then ill. The session is put off to 'a time TBC'.",
            "failure": "The mediator takes one look at the street and goes home. Both sides are left with a pamphlet.",
            "critical_failure": "The mediator takes one look at the street and resigns. It's in the paper the next day.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"council": "+1"}},
            "followup": {"event": "war_peace_party", "in_days": 1},
            "failure_followup": {"event": "war_standoff", "in_days": 1},
        },
        {
            "label": "Declare victory for the street",
            "description": "The saucer is bashed, the tea urn will live and the street hasn't surrendered.",
            "conditions": {"flags": ["war_side_street"]},
            "critical_success": "You stand on a bin and declare victory. The street roars, the saucer sulks, and Znarf, by the end, is packing his bags.",
            "success": "You declare victory, and the aliens, grudgingly, agree. They start to pack their things.",
            "mild_success": "You declare victory, and the aliens say 'fair enough'. They'll be leaving 'soon'.",
            "mild_failure": "You declare victory, but the aliens say 'we'll see'. Nobody moves.",
            "failure": "You declare victory, and the aliens declare it too. It turns into a long, shouty afternoon.",
            "critical_failure": "You declare victory, and a gnome lands on your head. The aliens declare victory over you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "+2"}},
            "followup": {"event": "war_street_wins", "in_days": 1},
            "failure_followup": {"event": "war_standoff", "in_days": 1},
        },
        {
            "label": "Declare victory for the aliens",
            "description": "The street has no more bunting and no more nerve. The saucer, slightly bashed, is still there.",
            "conditions": {"flags": ["war_side_aliens"]},
            "critical_success": "You declare victory on the saucer's own tannoy. The aliens cheer, the street sulks, and Znarf gives you a medal that plays a tune.",
            "success": "You declare victory, and the street, grudgingly, concedes. They hand over the tea urn, and a spare key.",
            "mild_success": "You declare victory, and the street says 'if we must'. It's the best you'll get.",
            "mild_failure": "You declare victory, but the street says 'over our dead bodies'. Which is a bit much.",
            "failure": "You declare victory, but the street declares it back, in a rather louder voice. It's a standoff.",
            "critical_failure": "You declare victory, and Mr Pemberton declares you a traitor, in front of everybody, with a very large hat.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "-2"}},
            "followup": {"event": "war_aliens_win", "in_days": 1},
            "failure_followup": {"event": "war_standoff", "in_days": 1},
        },
    ],
}
