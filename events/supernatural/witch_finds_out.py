# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_allotment_witch [supernatural/allotment_witch.py]: sabotage_her_marrow on high success (in 3 to 8 days)
# May book:
#   super_witch_marrow_show [supernatural/witch_marrow_show.py]: grow_her_a_new_one on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# The witch from plot 14 finds out about the sabotaged marrow.

EVENT = {
    "id": "super_witch_finds_out",
    "title": "Somebody Told the Witch",
    "description": "The witch from plot 14 is waiting at your allotment gate, holding the sad remains of her marrow in a shoebox. 'A little bird told me,' she says. The little bird is on her shoulder. It will not look at you.",
    "stages": ["adult", "senior"],
    "once": True,
    "conditions": {"flags": ["-witch_powers"]},
    "after": {
        "event": "super_allotment_witch",
        "option": "sabotage_her_marrow",
        "outcome": "success",
        "in_days": [3, 8],
    },
    "options": [
        {
            "label": "Own up",
            "conduct": "honest",
            "description": "It was you. You both know it.",
            "critical_success": "You tell her everything. She laughs until the bird falls off, and says honesty is the rarest thing on the allotments. She gives you a marrow seed that has never once failed.",
            "success": "You admit it. She sniffs, makes you weed plot 14 for an afternoon, and says you're even.",
            "mild_success": "You own up. She forgives most of it. Your runner beans stay a bit sulky.",
            "mild_failure": "She accepts the apology and curses only your radishes.",
            "failure": "You own up too late. Every courgette you grow now comes out shaped like a pointing finger.",
            "critical_failure": "You burst into tears before finishing. She takes this as a confession to far worse things and curses the whole shed.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
        },
        {
            "label": "Blame the slugs",
            "conduct": "shifty",
            "description": "They can't answer back.",
            "critical_success": "A slug rears up and confesses. Nobody can explain it. You are completely in the clear.",
            "success": "She examines a slug very closely and decides it does look guilty. You're off the hook.",
            "mild_success": "She half believes you. She'll be watching. So will the bird.",
            "mild_failure": "The slugs deny it through a spokesman. She gives you a long look.",
            "failure": "The slugs can prove they were elsewhere. She turns your wellies into something wet and noisy.",
            "critical_failure": "The slugs turn out to be friends of hers. All of them come to live in your kitchen.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
                "intelligence": "+S",
            },
        },
        {
            "label": "Grow her a new one",
            "description": "Make it right, the slow way.",
            "critical_success": "Your replacement marrow is bigger than hers ever was. She names it after you and you're both in the parish magazine.",
            "success": "After weeks of watering, you hand her a fine marrow. She holds it like a baby and nods.",
            "mild_success": "The new marrow is small but sincere. She takes it.",
            "mild_failure": "Your marrow comes out hollow. She says at least you tried, not very convincingly.",
            "failure": "The replacement marrow bursts on the handover, all over her hat.",
            "critical_failure": "You grow her a turnip by mistake. She has strong views on turnips.",
            "checks": {
                "fitness": 1,
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
        },
        {
            "label": "Hide in your shed",
            "description": "She can't stay there all day.",
            "critical_success": "She gets bored, leaves the shoebox and forgets the whole thing. You nap among the flowerpots.",
            "success": "You wait her out. By teatime the gate is clear.",
            "mild_success": "She leaves, but the bird stays at the window for an hour.",
            "mild_failure": "You're stuck in there till dark with one mint.",
            "failure": "The shed locks itself from the outside. You hear cackling.",
            "critical_failure": "The shed gets up on chicken legs and walks you back to her.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
