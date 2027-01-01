# The Recycling Inspector

EVENT = {
    "id": "admin_recycling_inspector",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Recycling Inspector",
    "description": (
        "A woman in a hi-vis tabard is standing by your bins with a clipboard and a torch. She lifts the lid of the blue one, sniffs, and writes something down.\n\n"
        "'Marking out of ten,' she says. 'So far you are on a four. There is a pizza box in here and it is not even clean.'"
    ),
    "options": [
        {
            "label": "Explain your system",
            "description": "You do have a system. It is mostly vibes.",
            "critical_success": "Your system, once explained, turns out to be better than the council's. She asks to take notes and leaves with a pamphlet you did not know you had written.",
            "success": "You walk her through your system with great confidence. She gives you a seven and a small laminated badge.",
            "mild_success": "She follows about half of it and raises you to a five, noting that confidence is not a recyclable material.",
            "mild_failure": "Halfway through your explanation you pull out a jar that was not meant to be seen. She writes 'jar' and underlines it twice.",
            "failure": "Your system falls apart under questions. She gives you a two and a leaflet with a cartoon hedgehog who is disappointed.",
            "critical_failure": "You explain so badly that she sits on the kerb and sighs for a full minute. You get a zero, and the hedgehog leaflet is delivered by hand.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Hurry out and sort it now",
            "description": "Pizza box out, tuna can rinsed, dignity restored.",
            "critical_success": "You sort the lot in four minutes flat. She times you, applauds once, and awards a perfect ten with a sticker.",
            "success": "You get it all sorted and rinsed while she watches. She nods and bumps you up to an eight.",
            "mild_success": "Most of it ends up in the right bin. She lets the yoghurt pot slide as a gesture of goodwill.",
            "mild_failure": "You sort fast but put a battery in the paper. She retrieves it with tongs and says nothing, which is worse.",
            "failure": "You tip the wrong bin over the pavement. Tins roll down the street while she tuts and notes the time.",
            "critical_failure": "You tip the glass bin and it goes everywhere. The whole street comes out to watch, and a neighbour films the lecture.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Offer her a cup of tea",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "admin_bin_day_calendar",
                                "option": "hide_the_bins_in_next_door_s_garden",
                            }
                        ]
                    },
                    "success": "She accepts the tea and agrees not to mention the business with the bins and next door. A six, and a stack of the good bin bags.",
                    "failure": "She says next door told her all about the bins, and now a custard cream. You are on a list.",
                }
            ],
            "description": "Nobody fines you while holding a biscuit.",
            "critical_success": "She stays for an hour, tells you about her allotment and gives you a ten out of ten for hospitality, which she says is not an official category.",
            "success": "She accepts the tea and rates you a six, leaving a stack of the good bin bags on your doorstep.",
            "mild_success": "She drinks the tea standing up and rates you a five, as the biscuits were a gentle bribe and she knows it.",
            "mild_failure": "She declines the tea but takes a biscuit for the road. The score stays at a four.",
            "failure": "She says bribing an official with a custard cream is a form of fraud. You are now on a list of people to watch.",
            "critical_failure": "You spill the tea on her clipboard and the ink runs. She has to redo your whole street, and your neighbours hear why.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Pretend to be out",
            "conduct": "shifty",
            "description": "Close the curtain. Breathe quietly.",
            "critical_success": "She waits ten minutes, shrugs and leaves. The bins score ten out of ten, because nobody was there to complain.",
            "success": "She knocks twice, sighs and leaves a card saying 'No Fault Found'. You celebrate quietly with a yoghurt.",
            "mild_success": "She leaves without incident, but a passing cat on your windowsill waves at her and she gives you a knowing look.",
            "mild_failure": "She spots your feet under the curtain. She knocks politely until you let her in, and she is not hurried.",
            "failure": "She takes the pizza box from the bin, writes your name on it and slides it through the letterbox with a note.",
            "critical_failure": "You are standing behind the curtain when it falls off the rail. She applauds slowly and gives you a zero for effort.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
        },
        {
            "label": "Talk shop",
            "key": "member_talk_shop",
            "description": "You've sat through the same bin training.",
            "critical_success": "You swap bin gossip until dusk. She gives your bins a ten and you a first look at the new caddies.",
            "success": "One look at your lanyard and it's an eight, between colleagues.",
            "mild_success": "She gives you a six, and asks if you can sort out her parking.",
            "mild_failure": "She's still waiting for Room 4 to answer her email. She takes it out on your pizza box.",
            "failure": "You call the blue bin green. She asks to see that lanyard again.",
            "critical_failure": "She audits you as staff, which is stricter. It takes all evening and there's a leaflet with your name on.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
