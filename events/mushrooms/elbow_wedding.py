# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   shroom_custard_ferry [mushrooms/custard_ferry.py]: any option (next day)
#   shroom_sock_court [mushrooms/sock_court.py]: any option (next day)
# Always books:
#   shroom_grand_cap [mushrooms/grand_cap.py]: any option (next day)
# --- End of story links ---

# Both roads meet here. A success wins a wedding favour, which helps with
# the Grand Cap (grand_cap.py).

GRAND_CAP = {"event": "shroom_grand_cap", "in_days": 1}
FAVOUR = {"flags": ["shroom_wedding_favour"]}

EVENT = {
    "id": "shroom_elbow_wedding",
    "title": "The Duke of Elbows Gets Married",
    "place": "toadstool_dream",
    "followup_only": True,
    "description": (
        "The Duke of Elbows is one enormous elbow in a top hat. His bride is a grandfather "
        "clock in a veil. A choir of tiny accountants is singing the seating plan.\n\n"
        "The Duke bends towards you. 'Splendid, you came! My best man has turned into a "
        "Tuesday. You'll have to help.'"
    ),
    "options": [
        {
            "label": "Give the best man's speech",
            "description": "You met the couple just now. Wing it.",
            "critical_success": "The clock strikes thirteen with joy. The Duke pushes a small wedding present into your hand and will not let you say no.",
            "success": "You tell a joke about elbows and knees that everyone loves. You are given a little wedding present.",
            "mild_success": "It is short and nobody cries, happy or sad. You get a small wedding present.",
            "mild_failure": "You call the bride 'the fridge'. There's a long tick.",
            "failure": "You tell a story about another elbow. The accountants stop singing.",
            "critical_failure": "You try to stop the wedding by accident, twice. The Duke is very upset and bent out of shape.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "sets": FAVOUR,
            "followup": GRAND_CAP,
            "failure_followup": GRAND_CAP,
        },
        {
            "label": "Dance with the accountants",
            "description": "They only know one dance, and they do it in neat rows.",
            "critical_success": "You lead a long dancing line that fixes every money record in the land. The bride throws you a wedding present.",
            "success": "You keep perfect time, which the bride takes as a great compliment. A wedding present is yours.",
            "mild_success": "You step on only a few accountants, and still get a present.",
            "mild_failure": "You're out of step and they make a note of it.",
            "failure": "You fall into the cake. It was also a guest.",
            "critical_failure": "You squash the entire brass section. They're fine, but flat, and furious.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "sets": FAVOUR,
            "followup": GRAND_CAP,
            "failure_followup": GRAND_CAP,
        },
        {
            "label": "Eat the buffet",
            "description": "Every dish is labelled with a feeling.",
            "critical_success": "You try the Contentment and the Quiet Pride. You have never felt so well. The cook slips you a present to take home.",
            "success": "The Mild Joy is excellent. You have seconds.",
            "mild_success": "You get the last of the Vague Optimism.",
            "mild_failure": "That was the Faint Regret. It repeats on you.",
            "failure": "A whole plate of Sunday Evening Worry. Why would anyone serve that?",
            "critical_failure": "You eat the Feeling of Having Left The Oven On, and it won't pass.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-L"},
            "critical_success_sets": FAVOUR,
            "failure_effects": {"stress": "+M"},
            "followup": GRAND_CAP,
            "failure_followup": GRAND_CAP,
        },
    ],
}
