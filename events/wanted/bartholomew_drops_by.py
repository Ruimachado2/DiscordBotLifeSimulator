# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wanted_sacred_llama [wanted/sacred_llama.py]: give_him_a_nice_scratch on a win (in 4 to 10 days)
# --- End of story links ---

# Follows being nice to the sacred llama: Bartholomew remembers a good scratch.

EVENT = {
    "id": "wanted_bartholomew_drops_by",
    "faction": "cult",
    "title": "Bartholomew at the Window",
    "description": "There's a llama looking through your kitchen window. Bartholomew has slipped his rope, walked across town and found you, and he's showing you the exact spot behind his ear that he wants scratched. Somewhere, faintly, thirty people are calling his name.",
    "once": True,
    "conditions": {"flags": ["-wanted_cult"]},
    "after": {
        "event": "wanted_sacred_llama",
        "option": "give_him_a_nice_scratch",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "options": [
        {
            "label": "Give him the scratch and walk him home",
            "conduct": "kind",
            "description": "Do it properly.",
            "critical_success": "The cult meets you halfway, sees him happily leaning against you and declares you Friend of the Fleece. There's a cake.",
            "success": "A nice walk. The cult is so grateful that they cry, and they give you a hand-knitted thank-you present.",
            "mild_success": "He walks home as slowly as he likes, which is very slowly. You get him there by dark.",
            "mild_failure": "He lies down in the middle of the zebra crossing for an hour.",
            "failure": "The cult sees him on your lead, thinks you stole him and says so loudly.",
            "critical_failure": "He kicks the back wall out of the bus shelter and looks at you as if you did it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"cult": "+2"}},
            "failure_sets": {"rep": {"cult": "-1"}},
        },
        {
            "label": "Let him stay for tea",
            "description": "He's clearly had a hard day.",
            "critical_success": "He sleeps by the oven like a great woolly dog and you've never felt so peaceful. The cult leaves a hamper when they collect him.",
            "success": "He eats your lettuce and hums. A lovely evening.",
            "mild_success": "He's good company, if damp.",
            "mild_failure": "He eats the curtains.",
            "failure": "He eats the curtains, the post and most of a cushion.",
            "critical_failure": "The cult finds him wearing your dressing gown and thinks this means you've joined them.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S"},
            "sets": {"rep": {"cult": "+1"}},
        },
        {
            "label": "Ring the cult to collect him",
            "description": "He's their llama.",
            "critical_success": "They arrive in a minibus, singing about how wonderful you are, and give you a small envelope of 'llama costs'.",
            "success": "They collect him with many thanks and only two leaflets.",
            "mild_success": "They take an age to arrive, and he breathes on you the whole time.",
            "mild_failure": "They insist on holding a meeting in your front room.",
            "failure": "They believe you lured him. There's a disappointed hum.",
            "critical_failure": "Bartholomew takes the betrayal personally and spits with tremendous accuracy.",
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
            "sets": {"rep": {"cult": "+1"}},
        },
        {
            "label": "Draw the curtains",
            "description": "There is no llama.",
            "critical_success": "He sighs, strolls home by himself and is found exactly where he should be. Nobody ever knows.",
            "success": "He waits a while, then wanders off.",
            "mild_success": "He waits a very long while.",
            "mild_failure": "He puts his head through the letterbox and hums.",
            "failure": "He sits against your front door until the cult arrives to ask why you're keeping him out.",
            "critical_failure": "He waits, hurt, in the rain. The cult finds him sneezing and knows whose window it was.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"rep": {"cult": "-1"}},
        },
    ],
}
