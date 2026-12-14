# The rival finds out about the mutation and makes the most of it.

EVENT = {
    "id": "reaction_rival_mutation_photos",
    "reaction": "mutation",
    "followup_only": True,
    "conditions": {"cast": {"rival": "met"}},
    "title": "{rival} Has a Camera",
    "description": (
        "Someone took a photo of your new mutation. That someone was {rival}.\n\n"
        "It's now on every lamp post in town, captioned 'WOULD YOU TRUST THIS PERSON?'. "
        "It's had four hundred shares online."
    ),
    "options": [
        {
            "label": "Lean into it: become a celebrity",
            "description": "If they want a mutant, they'll get a mutant.",
            "critical_success": "You do a photo shoot, a podcast and a ribbon-cutting at the garden centre. You're the town's favourite mutant. {rival} tears down their own posters in a rage.",
            "success": "You post a better photo, with a better caption. The internet is on your side. {rival} looks petty.",
            "mild_success": "Some people love it, some don't. At least it's your story now, not {rival}'s.",
            "mild_failure": "Your 'proud mutant' post gets fewer shares than the lamp post. {rival} reposts it with laughing faces.",
            "failure": "The internet decides you're a hoax. Somebody makes a meme. It's not a kind one.",
            "critical_failure": "A tabloid picks it up: 'LOCAL MUTANT IN FEUD'. {rival} is quoted as 'a concerned neighbour'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Take the posters down, quietly",
            "description": "All of them. Before breakfast.",
            "critical_success": "You get every last poster before anyone's up, and you find {rival}'s receipt from the print shop. You frame it.",
            "success": "You get most of them. The rest are rained on by lunch. It blows over.",
            "mild_success": "You get the ones on your street. Other streets will have to cope.",
            "mild_failure": "Every poster you take down, {rival} puts up two. It's like fighting a hydra made of paper.",
            "failure": "You're caught tearing down posters by a police officer, who thinks you're the vandal.",
            "critical_failure": "You fall off a ladder taking down the highest poster. {rival} takes a photo of that too.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
        },
        {
            "label": "Turn up at {rival}'s door, mutation first",
            "description": "Let them see it up close.",
            "critical_success": "{rival} opens the door, sees it moving, and slams it shut. Through the letterbox they agree to delete everything. They're actually terrified of you now.",
            "success": "{rival} goes pale. The posters are gone by evening, and so is their smirk.",
            "mild_success": "{rival} pretends not to be scared. Their hand is shaking. That'll do.",
            "mild_failure": "{rival} isn't in. Their mum is. She is not impressed and calls you rude.",
            "failure": "{rival} films the whole thing and posts it as 'MUTANT THREATENS LOCAL HERO'.",
            "critical_failure": "Your mutation chooses that moment to misbehave. {rival} films it. You have never been less frightening.",
            "checks": {"social": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M"},
            "sets": {"cast": {"rival": "+2"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
    ],
}
