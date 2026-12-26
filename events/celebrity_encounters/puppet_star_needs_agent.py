# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_grumbleboots_premiere [celebrity_encounters/grumbleboots_premiere.py]: any option except walk_away_very_quickly on a win (in 7 to 15 days)
# --- End of story links ---

# Mr Grumbleboots Wants a Word

EVENT = {
    "id": "celeb_puppet_star_needs_agent",
    "title": "Mr Grumbleboots Wants a Word",
    "description": (
        "Mr Grumbleboots, the grumpy badger puppet from the children's show "
        "you watched every morning as a kid, is sitting alone at a bus "
        "shelter. Nobody's hand is inside him.\n\n"
        "'My puppeteer retired to Spain,' he says, lighting a tiny pipe. "
        "'I'm not going back to the felt bin. I need a new hand. And an agent.'"
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Become his puppeteer",
            "description": "Your hand. His career.",
            "critical_success": "Mr Grumbleboots's comeback show is a smash. Kids and grown-ups adore him. You get a share of the merchandise and a lifetime of fan mail.",
            "success": "You do a show at the local library. The children scream with joy. Mr Grumbleboots pretends not to be moved.",
            "mild_success": "The show is fine, though he keeps correcting your voice for him mid-performance.",
            "mild_failure": "He complains that your hand is 'too sweaty for a professional'. The audience hears all of it.",
            "failure": "He bites your fingers on stage, then claims it was improvised. The kids think it's hilarious. You don't.",
            "critical_failure": "He refuses to let go of your hand. You go to school and to bed with a grumpy badger on your arm for a week.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M", "money": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Negotiate him a comeback",
            "description": "You've seen a lot of telly. That counts as experience.",
            "critical_success": "You get him his own late-night chat show, 'Grumbleboots After Dark'. He insists you sit on the sofa every week.",
            "success": "A streaming channel signs him for a series. Your percentage pays for a very nice pair of trainers.",
            "mild_success": "You get him a spot on a cereal advert. He hates it, but the money's good.",
            "mild_failure": "The TV executives think you're a child doing a voice. Which, to them, you are.",
            "failure": "He fires you by letter, written on felt. It's surprisingly hurtful.",
            "critical_failure": "You sign him to a show about grumpy badgers. He turns out to be terrified of other badgers. He blames you, publicly, on air.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "intelligence": "+S", "stress": "+S"},
        },
        {
            "label": "Take him to a nice café",
            "description": "He looks like he needs a cup of tea.",
            "critical_success": "You talk for hours. He tells you the secret history of children's television, all of it scandalous. You've never laughed so much.",
            "success": "He has a little tea from a thimble and cheers up. He calls you 'not bad, for a human'.",
            "mild_success": "He's grumpy, but in a warm way. You split a scone.",
            "mild_failure": "The café won't serve puppets. He gets very loud about his rights.",
            "failure": "He storms out without paying and you're left with the bill for six cream teas he ordered 'for the road'.",
            "critical_failure": "He gets into a fight with a ventriloquist's dummy at the next table. The café bans you both for life.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "money_lost": {"failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Walk away very quickly",
            "description": "Puppets shouldn't be able to smoke pipes.",
            "critical_success": "You make it home, have a lie down and decide it was a dream. You feel wonderfully calm about the whole thing.",
            "success": "You get away. Somewhere behind you, a badger mutters 'typical'.",
            "mild_success": "You get away, but you can't watch children's telly for a while.",
            "mild_failure": "He shouts insults at you all the way down the street. Some of them are quite clever.",
            "failure": "He follows you home on the bus and sits on your bed all night, judging you.",
            "critical_failure": "He writes a tell-all memoir and you're in chapter one, 'The Human Who Walked Away'. It's a bestseller.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
