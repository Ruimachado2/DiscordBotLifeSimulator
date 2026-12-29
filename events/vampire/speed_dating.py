# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   vamp_morwenna_calls [vampire/morwenna_calls.py]: flirt_with_the_hunters_anyway on a win (in 3 to 8 days), if its conditions hold
# --- End of story links ---

# Speed Dating
# A singles night where every date seems to be carrying a stake.

EVENT = {
    "id": "vamp_speed_dating",
    "forms": ["vampire"],
    "conditions": {
        "partner": "single",
        "not_happened": [{"event": "vamp_morwenna_toothbrush"}],
    },
    "weight_grows": 0.3,
    "no_tokens": True,
    "title": "Speed Dating",
    "description": (
        "You've signed up for a speed-dating night at the community hall. "
        "Three minutes per date, then a bell.\n\n"
        "The first date sits down. She's wearing a garlic necklace, a "
        "crucifix earring and a badge that says 'ASK ME ABOUT STAKES'. "
        "So is the second date. So, you notice, is everyone."
    ),
    "options": [
        {
            "label": "Flirt with the hunters anyway",
            "description": "They're quite attractive, in a dangerous way.",
            "critical_success": "Your charm is so overwhelming that the whole room forgets why they came. You leave with nine phone numbers and no stake wounds.",
            "success": "A hunter called Morwenna laughs at all your jokes. She's still holding a stake, but loosely.",
            "mild_success": "The dates go well, but they keep asking why you won't eat the garlic bread.",
            "mild_failure": "One date sprinkles holy water on you 'for luck'. You sizzle politely.",
            "failure": "The bell rings and every hunter in the room reaches into their handbag at once.",
            "critical_failure": "You lean in for a kiss and get a mouthful of garlic necklace. You flee the hall, blistered and alone.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L", "stress": "+S"},
            "failure_effects": {"health": "-XL", "happiness": "-M"},
            "deadly": "Speed-dated a vampire hunter. The third date was a stake dinner",
        },
        {
            "label": "Pretend to be a hunter too",
            "description": "Steal a badge. Talk about stakes. Fit in.",
            "critical_success": "You're so convincing they make you president of the club. You send them all on a hunt in the wrong country.",
            "success": "You talk about stakes with real passion. They believe you completely.",
            "mild_success": "They believe you, but now you've agreed to go on a hunt with them next weekend.",
            "mild_failure": "You call a stake 'the pointy wooden thing'. A few people raise an eyebrow.",
            "failure": "They ask you to demonstrate a stake technique on a dummy. You faint at the sight of it.",
            "critical_failure": "They take a group photo. You're not in it. You're very obviously not in it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"health": "-L", "stress": "+M"},
            "deadly": "Joined the vampire hunters' club as a disguise and was voted the first target",
        },
        {
            "label": "Climb out of the toilet window",
            "description": "The classic escape.",
            "critical_success": "You slip out, turn into a bat and fly home under a beautiful moon. You never date again, and it's fine.",
            "success": "You get out. A bit undignified, but alive. Well, undead.",
            "mild_success": "You get out, but leave your cape behind. A hunter keeps it as a trophy.",
            "mild_failure": "You get stuck halfway out. A kind old man pushes you through from the inside.",
            "failure": "You fall out of the window into the hunters' minibus. They're all getting in.",
            "critical_failure": "You climb into the cleaning cupboard by mistake. They find you at closing time.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
        {
            "label": "Find the one other vampire in the room",
            "description": "That pale man by the radiator looks familiar...",
            "critical_success": "It's another vampire and it's love at first bite. You run off into the night together, and you're officially an item by dawn.",
            "success": "You and the other vampire sneak off to a lovely late-night cafe. Lots in common.",
            "mild_success": "It is a vampire. He's lovely, but he talks about the 1600s a lot. A real lot.",
            "mild_failure": "He's not a vampire. He's just from Swindon. He's very nice about it.",
            "failure": "He's a hunter in pale make-up. A clever disguise. You barely escape.",
            "critical_failure": "He's the hunters' leader. He's been waiting for you. You leave through the wall.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "critical_success_sets": {"partner": "dating"},
            "failure_effects": {"health": "-L"},
        },
    ],
}
