# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   spider_matters_of_state [mutant_spider/matters_of_state.py]: accept_the_crown on a win (in 3 to 9 days), if its conditions hold
# --- End of story links ---

# The Spider Parliament
# The town's spiders have noticed you. They'd like a word.

EVENT = {
    "id": "spider_parliament",
    "conditions": {"flags": ["spider_powers"]},
    "once": True,
    "title": "The Spider Parliament",
    "description": (
        "You wake up in your loft, wrapped loosely in silk, in front of "
        "several hundred spiders sitting in neat rows.\n\n"
        "A large, elderly house spider in a tiny wig clears its throat. "
        "The Spider Parliament is in session, and the only item on the "
        "agenda is you."
    ),
    "options": [
        {
            "label": "Accept the crown",
            "description": "They want you as their monarch. Why not?",
            "critical_success": "You are crowned in a glittering ceremony. From now on spiders tidy your house, catch your flies and never, ever go in the bath.",
            "success": "You're crowned Monarch of All Spiders. The house has never been so free of wasps.",
            "mild_success": "You're crowned, but there's a lot of paperwork. Spiders love paperwork. They write it in silk.",
            "mild_failure": "The crown is a thimble and it doesn't fit. Half the parliament walks out, and someone bites your ankle on the way.",
            "failure": "The opposition stages a coup during the ceremony. You're deposed, and nibbled, before you've even sat down.",
            "critical_failure": "The coronation feast turns out to be a feast of you. You escape through the skylight wearing nothing but a thimble.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": "-L", "happiness": "-S"},
            "deadly": "Wrapped up and politely eaten at the Spider Parliament's annual dinner",
        },
        {
            "label": "Give a speech on spider rights",
            "description": "No more being flushed down plugholes.",
            "critical_success": "The parliament gives you a standing ovation with every leg. You're made an honorary spider, with a lifetime supply of flies.",
            "success": "Your speech goes down very well. The spiders promise to stay out of your shoes.",
            "mild_success": "The speech is a hit, but now you've promised to campaign for them. A deputation follows you everywhere.",
            "mild_failure": "You get their leader's name wrong. Spiders hold grudges, and nip.",
            "failure": "You mention a vacuum cleaner by mistake. Chaos. You get bitten in eleven places.",
            "critical_failure": "Your speech starts a spider civil war in the loft. Both sides blame you, and both sides bite.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Explain you're mostly human",
            "description": "A misunderstanding. Lovely to meet you all.",
            "critical_success": "Charmed by your honesty, they give you an ambassador: a tiny spider that rides on your shoulder and gives good advice.",
            "success": "They understand and let you go, with a little silk scarf as a parting gift.",
            "mild_success": "They let you go, but they want you back for Thursday's debate.",
            "mild_failure": "They let you go after a vote. It's close. Very close. You don't sleep well.",
            "failure": "The parliament takes offence and moves into your bedroom in protest.",
            "critical_failure": "They declare you a traitor to spiderkind. Every spider in town now leaves you little hostile notes.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Escape through the loft hatch",
            "description": "Wriggle free and run.",
            "critical_success": "You wriggle free, drop through the hatch and slam it. The parliament adjourns, impressed by your speed.",
            "success": "You escape. The loft is officially theirs now. You'll keep the Christmas decorations somewhere else.",
            "mild_success": "You escape, but leave your slippers behind. The spiders keep them as a trophy.",
            "mild_failure": "You fall through the hatch and land on the landing with a thud, still wrapped in silk.",
            "failure": "You drop through the hatch and fall all the way down the stairs.",
            "critical_failure": "You tumble through the hatch, down the stairs and out the front door, still wrapped in silk, into the path of the milk float.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-L"},
        },
    ],
}
