# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_vamp_castle_invitation [vampire/after_vamp_castle_invitation.py]: decline_politely on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# An Invitation to the Castle

EVENT = {
    "id": "vamp_castle_invitation",
    "conditions": {"form": "human"},
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2.4,
    "once": True,
    "title": "An Invitation to the Castle",
    "description": (
        "A black envelope sealed with red wax arrives. You are invited to "
        "a dinner party at Castle Grimsby, hosted by a Count you have "
        "never heard of.\n\n"
        "The dress code is 'formal, with cape'. The dinner starts at "
        "midnight. The menu just says 'you'll see'."
    ),
    "options": [
        {
            "label": "Accept the Count's offer of eternal life",
            "description": "Never age. Never get ill. Never see the sun.",
            "critical_success": "The Count bites you with perfect manners and also gives you a cape, part of the castle and a very soft coffin. You are immortal and extremely well dressed.",
            "success": "The Count bites you, very politely. You wake in a coffin feeling fabulous and immortal. You'll never die of old age, but people will come looking for you.",
            "mild_success": "The Count bites you, then falls asleep halfway through. You are a vampire now, but nobody finished explaining it, and you spend the first week learning the bat thing from a leaflet.",
            "mild_failure": "The Count hesitates, checks your blood type against a list and declines. You go home human, with a plaster and a complimentary breadstick.",
            "failure": "The Count changes his mind halfway through and you just get a hickey. It doesn't fade for weeks.",
            "critical_failure": "The Count lunges, trips over the cape and bites the coat stand instead. You are blamed for the coat stand. You are not invited back.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "health": "+L"},
            "failure_effects": {"social": "-S"},
            "sets": {"form": "vampire"},
        },
        {
            "label": "Go for the food, leave before dessert",
            "description": "Free dinner. Quick exit.",
            "critical_success": "You eat four courses, pocket a spoon and slip out of the window as the dessert trolley arrives empty. The Count sends a note: 'Well played.'",
            "success": "The food is amazing and you slip away before 'dessert', which you suspect was going to be you.",
            "mild_success": "You escape before dessert, but in the rush you leave a shoe behind. The Count keeps it in a glass case, which is unsettling.",
            "mild_failure": "You almost reach the door, but the Count asks if you'd like 'just a nibble' and doesn't wait for an answer. You're a vampire now. At least you had the soup.",
            "failure": "Dessert arrives early. It is you. You wake up pale, thirsty and allergic to garlic bread.",
            "critical_failure": "You fall asleep in the cheese course and wake up undead in a coffin, wearing a name badge that says 'Dessert (Former)'. Garlic bread now makes you scream.",
            "critical_failure_effects": {"stress": 35},
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "money": "+XS"},
            "failure_sets": {"form": "vampire"},
        },
        {
            "label": "Bring a garlic baguette as a gift",
            "description": "Polite and protective.",
            "critical_success": "The Count flees shrieking through a stained-glass window. The other guests declare you the hero of the evening and eat the whole dinner without fear.",
            "success": "The Count hisses, retreats and spends the evening sulking in a turret. Everyone else has a lovely time.",
            "mild_success": "The Count hisses and retreats to a turret, but so does the vegan guest, who is also very offended. Half the party thanks you.",
            "mild_failure": "The Count accepts the baguette with a pained smile and puts it in a cupboard. Everyone saw. Nobody mentions it, loudly.",
            "failure": "The Count is not a vampire, just Italian and very offended by your baguette. Awkward.",
            "critical_failure": "The Count is a celebrated baker and your baguette is shop-bought and stale. The guests applaud as a butler escorts you out, holding it at arm's length.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Decline politely",
            "description": "Reply: no thank you, I'm busy.",
            "critical_success": "The Count replies with a beautiful card, the wine and a standing promise never to invite you again. You sleep soundly for weeks.",
            "success": "The Count sends a gracious card back and a bottle of very old, very red wine. You don't drink it.",
            "mild_success": "The Count accepts your regrets graciously, but adds you to a mailing list. Black envelopes arrive every Tuesday.",
            "mild_failure": "The Count is a little hurt. A single bat hangs outside your bedroom window for a week, sighing.",
            "failure": "The Count is hurt. Bats circle your house every night for a month.",
            "critical_failure": "The Count is devastated and holds the dinner party in your garden instead. It starts at midnight. You are not invited.",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_vampire"], "form": ["human"]},
                    "success": "You've done eternal life already. The Count sends a gracious card back, addressed 'To a returning member', with a bottle of very red wine.",
                    "critical_success": "The Count remembers you and quite understands. He sends your old cape, dry-cleaned.",
                    "failure": "The Count takes it personally, after everything you shared. Bats circle your house every night for a month.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Show your Household key",
            "key": "member_show_household_key",
            "description": "You work for a vampire house. You're not on the menu.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "The Count recognises Lady Sallow's key, seats you beside him and sends you home with a case of something expensive.",
            "success": "'Of the Household!' says the Count. You have a lovely dinner and nobody so much as looks at your neck.",
            "mild_success": "He's polite about it, but you're seated with the staff. The staff have the better pudding.",
            "mild_failure": "He says Lady Sallow still has his punchbowl. You spend dinner promising to look for it.",
            "failure": "He and Lady Sallow aren't speaking. You're shown to the door between courses.",
            "critical_failure": "He mistakes you for the caterer and you wash up until dawn.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
