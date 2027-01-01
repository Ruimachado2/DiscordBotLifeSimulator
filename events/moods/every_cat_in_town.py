# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   moods_ginger_tribute [moods/moods_ginger_tribute.py]: adopt_the_ginger_one on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# Every Cat in Town: only while the character smells of fish.

EVENT = {
    "id": "moods_every_cat_in_town",
    "title": "Every Cat in Town",
    "description": (
        "You still smell of fish, and word has got around. Not among people. "
        "Among cats.\n\n"
        "There are now fourteen of them outside your front door, sitting in neat "
        "rows, waiting. A ginger one at the front appears to be in charge."
    ),
    "conditions": {"flags": ["mood_smells_of_fish"]},
    "weight": 3,
    "options": [
        {
            "label": "Lead them through town",
            "description": "A parade. Why not.",
            "critical_success": "You walk through town with fourteen cats in formation behind you. Children cheer, Mayor {mayor} salutes and somebody makes it a yearly festival.",
            "success": "Your cat parade stops traffic in the best way. Strangers film it, and the ginger one rides on your shoulder like a general.",
            "mild_success": "The parade goes well for three streets, then the cats spot a pigeon and the formation dissolves. Still, people loved it.",
            "mild_failure": "The cats follow you, but so does the dog from number four. It's chaos, and you are blamed for it.",
            "failure": "The cats lead you, not the other way round, straight into the fishmonger's. You are asked to pay for a lot of salmon.",
            "critical_failure": "The cats turn on you the moment they realise you don't actually have any fish. You are chased into a hedge by a furious ginger general.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "standing": {"critical_success": {"council": "+1"}},
            "sets": {"flags": ["mood_viral"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "critical_failure_effects": {"health": -30, "happiness": -20},
        },
        {
            "label": "Adopt the ginger one",
            "conduct": "kind",
            "description": "It has clearly chosen you.",
            "critical_success": "The ginger cat moves in, dismisses the other thirteen with one look and sleeps on your feet every night. You've never felt so protected.",
            "success": "The ginger cat walks in like it owns the place. It does now. The others leave, respectfully.",
            "mild_success": "The ginger cat moves in, but insists on a specific cushion, a specific bowl and your specific chair.",
            "mild_failure": "The ginger cat considers your offer, sniffs you once and walks away. Apparently the smell was the only thing it liked.",
            "failure": "You reach for the ginger cat and it slaps you, firmly. The other thirteen watch in silence.",
            "critical_failure": "You pick up the ginger cat and all fourteen climb on at once. You go down under a purring heap and are never got out in time.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-S"},
            "failure_effects": {"happiness": "-S", "health": "-S"},
            "sets": {"pets": "+1"},
            "deadly": "Buried under fourteen ginger cats",
        },
        {
            "label": "Have a very long shower",
            "description": "Scrub until it stops.",
            "critical_success": "You scrub so hard you come out smelling of lavender and fresh air. The cats sigh and leave. One leaves a dead mouse as a thank-you.",
            "success": "Three bottles of shower gel later, the smell is gone. The cats wander off, disappointed.",
            "mild_success": "Most of the smell comes off. The cats lose interest, apart from one, who stays to keep an eye on you.",
            "mild_failure": "You run out of hot water halfway through. You smell of fish and of coconut now, which is worse.",
            "failure": "The shower gel turns out to be fish-scented, a free sample from the market. The cats double in number.",
            "critical_failure": "The cats get in through the bathroom window while you're showering. There is screaming. Some of it is yours.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "sets": {"flags": ["-mood_smells_of_fish"]},
        },
        {
            "label": "Hide indoors until it passes",
            "description": "They can't wait forever. Can they?",
            "critical_success": "You curl up with a book and a film. When you look out the next morning, the cats have gone and left the street tidier than they found it.",
            "success": "The cats get bored by teatime and wander off. You enjoy a quiet day in.",
            "mild_success": "Most of the cats leave by evening. The ginger one stays on the wall, watching your window. Watching you.",
            "mild_failure": "The cats stay all day and start meowing at 3am, in unison, like a choir.",
            "failure": "The cats sit on the doorstep all day and the neighbours complain to you about 'your cats'.",
            "critical_failure": "By evening there are forty cats. A local news van turns up. You are interviewed through the letterbox.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}
