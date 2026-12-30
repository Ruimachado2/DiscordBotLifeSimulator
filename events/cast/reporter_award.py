# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_reporter_award [cast/after_cast_reporter_award.py]: pocket_the_chips_and_leave on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Gary's cleverest trap: an award for honesty.

EVENT = {
    "id": "cast_reporter_award",
    "title": "Most Honest Person of the Year",
    "description": (
        "A gold envelope: you have won 'Most Honest Person of the Year'. Please come "
        "to the back room of the chip shop and give a speech in which you share "
        "something you have never admitted.\n\n"
        "The host has a very familiar notebook and a name badge reading 'Not {reporter}'."
    ),
    "conditions": {"cast": {"reporter": "met"}},
    "weight": 3,
    "options": [
        {
            "label": "Give a very dull speech",
            "description": "Twenty minutes on your socks.",
            "critical_success": "The speech is so dull that {reporter} falls asleep, and you take the trophy home. It is a real chip fork, painted gold.",
            "success": "Nobody learns anything. {reporter} looks broken by the sock section.",
            "mild_success": "You get through it, though he asks a sharp question about your third sock.",
            "mild_failure": "You mention a sock with a hole. 'A code,' he breathes.",
            "failure": "Halfway through, you admit something real by accident. It was about a biscuit. He makes it about the crown.",
            "critical_failure": "You ramble into your whole diary. He records every word.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "cast_reporter_wheelie_bin"}]},
                    "success": "You talk about bin collection days for half an hour. {reporter}, who has been hurt by bins before, has to step outside.",
                    "failure": "Halfway through, you admit you have feelings about your own bin. He writes it down with a shaking hand.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"reporter": "-1"}},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Admit something silly",
            "description": "You once ate a candle.",
            "critical_success": "The room loves you. {reporter} cries, hugs you and says the truth was 'braver than he hoped'.",
            "success": "A good laugh all round. Even he admits it isn't a cover-up.",
            "mild_success": "People laugh. He writes 'candle = state secret?' and underlines the question mark.",
            "mild_failure": "He says a real commoner would never eat a candle. It gets worse from there.",
            "failure": "The headline is 'ROYAL CANDLE SCANDAL'.",
            "critical_failure": "The candle story goes national. Candle makers write to you.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-M"},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Pocket the chips and leave",
            "description": "It's still free food.",
            "critical_success": "You leave with the chips, the trophy and his list of questions, which you read for a laugh.",
            "success": "Free chips, no speech. A fine evening.",
            "mild_success": "You escape with a small portion.",
            "mild_failure": "He follows you home asking why royalty takes so much vinegar.",
            "failure": "You slip on a chip in front of everyone. 'A royal fall,' he writes.",
            "critical_failure": "The chip shop bans you for 'disrupting a ceremony'.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
