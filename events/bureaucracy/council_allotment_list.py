# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_allotment_list [bureaucracy/after_council_allotment_list.py]: give_your_place_to_number_one on a loss (in 2 to 8 days)
#   after_council_allotment_list_well [bureaucracy/after_council_allotment_list_well.py]: give_your_place_to_number_one on a win (in 2 to 8 days)
# --- End of story links ---

# The allotment waiting list

EVENT = {
    "id": "council_allotment_list",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council Allotment List",
    "description": "A letter from the council: you have risen to number two on the allotment waiting list. You don't remember joining it. Number one is a man who's been waiting since before the allotments.",
    "options": [
        {
            "label": "Go and see the plot",
            "description": "Measure it with your eyes.",
            "critical_success": "The man at number one has decided he only likes waiting. The plot is yours to dig, and it's full of strawberries.",
            "success": "You're given a trial corner and pull up a radish the size of your fist.",
            "mild_success": "You're allowed to water somebody else's beans, which is nice in its way.",
            "mild_failure": "You see the plot from the gate. It's mostly bramble, and some of it gets you.",
            "failure": "The gate is locked and the council has the only key, in a drawer, somewhere.",
            "critical_failure": "You step on the rake belonging to the man at number one. He watches you do it.",
            "checks": {"fitness": 1},
            "effects": {"health": "+S", "happiness": "+M"},
        },
        {
            "label": "Give your place to number one",
            "description": "He has waited long enough.",
            "critical_success": "He's so moved that the whole allotment society adopts you, and you're never short of a cabbage again.",
            "success": "He shakes your hand for a full minute. There are courgettes on your step all week.",
            "mild_success": "He takes it, says thank you, and looks slightly lost without something to wait for.",
            "mild_failure": "He thinks it's a trick and writes to the council about you.",
            "failure": "The form for giving up a place puts you back at the bottom, and him too.",
            "critical_failure": "He bursts into tears. Waiting was all he had. Everyone looks at you.",
            "conduct": "kind",
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Query the letter at the town hall",
            "description": "Who put your name down?",
            "critical_success": "The clerk finds your name in handwriting from long before you were born, apologises, and gives you a voucher for seeds and a sit down.",
            "success": "It turns out to be a simple mix-up, sorted in minutes by a very nice clerk.",
            "mild_success": "The clerk can't say who did it, but lends you a biro.",
            "mild_failure": "You leave on two waiting lists instead of one.",
            "failure": "You queue all afternoon to be told allotments is on Thursdays.",
            "critical_failure": "You're put in charge of the list.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
        },
        {
            "label": "Grow something on the windowsill",
            "description": "Who needs a plot?",
            "critical_success": "One tomato plant goes wild and feeds half the road.",
            "success": "Fresh herbs, no mud, no committee.",
            "mild_success": "The cress comes up. You're proud of the cress.",
            "mild_failure": "It grows sideways, towards the allotments, longingly.",
            "failure": "You overwater it into soup.",
            "critical_failure": "Something comes up that isn't what was on the packet, and it hisses.",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
