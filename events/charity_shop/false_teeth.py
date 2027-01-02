# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_day_centre [charity_shop/day_centre.py]: track_down_the_owners on a big win (in 3 to 9 days)
# --- End of story links ---

# A Carrier Bag of Teeth

EVENT = {
    "id": "thrift_false_teeth",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.8,
    "title": "A Carrier Bag of Teeth",
    "description": "Somebody has given the shop a carrier bag with eleven sets of false teeth in it. No note. The woman in charge looks at you, then at the bag, then goes to lunch.",
    "options": [
        {
            "label": "Price them individually",
            "description": "A home for every smile.",
            "critical_success": "A film company buys the lot for a horror picture and pays handsomely.",
            "success": "A set sells within the hour to a gentleman who says they're 'better than his'.",
            "mild_success": "You price ten before one of them clicks at you, and you leave that one blank.",
            "mild_failure": "A customer recognises a set and demands to know how you got it.",
            "failure": "One set bites you as you're sticking on the label.",
            "critical_failure": "They all start chattering at once and the shop has to close.",
            "effects": {"happiness": "+S", "intelligence": "+XS"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Track down the owners",
            "description": "Somebody out there can only eat soup.",
            "critical_success": "You reunite all eleven. There's a party at the day centre with toffee, and you're the guest of honour.",
            "success": "Seven happy people can eat apples again because of you.",
            "mild_success": "You find one owner, who says she'd rather not have them back.",
            "mild_failure": "You spend the afternoon asking strangers to smile.",
            "failure": "You give a man the wrong set and he's too polite to say.",
            "critical_failure": "You're reported for going door to door with a bag of teeth.",
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Put the bag in the back",
            "description": "This is not your job. You're not even paid.",
            "critical_success": "When you next look there's a thank-you card in the bag and a crisp note. You don't ask.",
            "success": "Out of sight, out of your thoughts.",
            "mild_success": "You hear a faint clack now and then, but you can live with it.",
            "mild_failure": "The woman in charge comes back and hands it straight to you again.",
            "failure": "You put it on a high shelf, and it comes down on your head.",
            "critical_failure": "You put it in the changing room by mistake. The scream is heard at the bus stop.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
