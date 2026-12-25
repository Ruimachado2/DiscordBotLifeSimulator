# The Noise Abatement Officer

EVENT = {
    "id": "admin_shower_noise_complaint",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Noise Abatement Officer",
    "description": (
        "A man in a cagoule is standing outside your bathroom window with a decibel meter. A neighbour has complained about your singing in the shower, and he has been sent to log it.\n\n"
        "'I'll wait,' he says, holding up a flask. 'Take your time. I don't mind.'"
    ),
    "options": [
        {
            "label": "Sing even louder",
            "description": "If they want a performance they can have one.",
            "critical_success": "The officer is moved to tears. He puts his meter down, applauds, and records the volume as 'tasteful'. A neighbour requests an encore.",
            "success": "The meter peaks, but the officer admits he knows every word. He lets you off with a smile and a request for the next song.",
            "mild_success": "You are loud and decently in tune. He stamps the report 'borderline' and leaves humming.",
            "mild_failure": "Your top note startles a pigeon. He writes down 'high' and underlines it, and not in a kind way.",
            "failure": "You crack on the big note and the whole street hears it. The meter records a new local record and a formal warning is posted.",
            "critical_failure": "Your voice shatters a glass on the windowsill. The officer files the incident under 'destruction of property' and photographs the glass.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"happiness": "+L", "social": "+S"},
        },
        {
            "label": "Switch to humming",
            "description": "A quiet, dignified hum. Nobody can complain about that.",
            "critical_success": "Your humming is so soothing that the officer falls asleep on the wall. He wakes up an hour later and cancels the case.",
            "success": "The meter barely moves. He apologises for the trouble and leaves a leaflet on 'musical consideration'.",
            "mild_success": "He logs the humming as acceptable, though he mentions that it was 'very hummy'.",
            "mild_failure": "The humming drifts into a hummed duet with the boiler. He takes a reading and frowns.",
            "failure": "The hum is lower than expected and rattles the window. He records it as a 'sub-bass nuisance' and adds a second form.",
            "critical_failure": "Your hum finds the exact pitch of every drainpipe on the street. The whole row hums back, and the officer has to sit down.",
            "checks": {"health": 1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Invite him in to judge",
            "description": "Let him hear the full show in person.",
            "critical_success": "He listens, tears up and then joins in on the chorus. You are both fined for noise, but a neighbour sends you a cake.",
            "success": "He sits in the lounge, listens to three songs and declares you 'perfectly pleasant'. The case is closed.",
            "mild_success": "He listens politely and says it is 'better than the last one'. You decide not to ask about the last one.",
            "mild_failure": "He listens to one verse, then takes out earplugs and apologises.",
            "failure": "He listens, sighs and says the complaint is, regrettably, 'founded'. He gives you a guide to sound insulation.",
            "critical_failure": "He listens to one chorus, then asks, with real concern, whether you are all right. The visit lasts three hours.",
            "checks": {"social": 1},
            "money_lost": {"critical_success": "-XS"},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Shower in silence",
            "description": "No singing. Only water and shame.",
            "critical_success": "The silence is so complete that the officer files a note praising your 'exemplary quiet', and the street thanks you for it.",
            "success": "The officer logs a quiet shower and leaves. A neighbour waves, and you feel slightly sad about it.",
            "mild_success": "The shower is silent but you hum internally. He suspects nothing, and neither does anyone else.",
            "mild_failure": "You sneeze loudly in the steam. The meter jumps, and he writes down 'sneeze: aggressive'.",
            "failure": "You slip on the soap and shout. He notes the volume and the creativity of the language.",
            "critical_failure": "You drop the shampoo and yell a word that is in no known dictionary. He records it for science.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "happiness": "-XS"},
        },
    ],
}
