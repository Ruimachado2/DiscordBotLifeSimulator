# The Sat Nav Row

EVENT = {
    "id": "family_sat_nav_row",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Sat Nav Row",
    "description": (
        "Your family is on a long drive to a cousin's, and the sat nav and your dad have fallen out. The sat nav has been saying 'recalculating' in a very passive-aggressive voice for forty minutes.\n\n"
        "Your dad says he knows a short cut. Your mum has stopped speaking. The sat nav hasn't."
    ),
    "options": [
        {
            "label": "Back the sat nav",
            "description": "Trust the machine.",
            "critical_success": "You follow the sat nav faithfully and arrive early. The cousin's family is waiting on the drive with a banner. Dad says nothing, magnificently.",
            "success": "You follow the sat nav and arrive on time. Dad grumbles and later admits it was 'about right'.",
            "mild_success": "The sat nav gets you there, but via a ford. The car comes out of it eventually.",
            "mild_failure": "The sat nav takes you the long way round by a field. Dad starts a sentence that begins 'I told you'.",
            "failure": "The sat nav says 'turn left' at a lake. You do not turn left. The sat nav is offended.",
            "critical_failure": "You follow the sat nav to a car park that is also somehow a roundabout. You orbit it for ten minutes in silence.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Back your dad's short cut",
            "description": "Father knows best, in theory.",
            "critical_success": "Dad's short cut turns out to be brilliant and saves twenty minutes. He wears it like a crown for the rest of the weekend.",
            "success": "Dad's short cut mostly works. He tells everyone about it for a month.",
            "mild_success": "The short cut works, but comes with a surprise cow. Everyone is a bit more awake.",
            "mild_failure": "The short cut ends at a gate. Dad says it was open last time. 'Last time' was 1994.",
            "failure": "The short cut ends in a dead end, a very small boy on a bike and a loud argument.",
            "critical_failure": "The short cut leads to the next county. You phone the cousin from a pub car park and hear her laugh.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Navigate with the road atlas",
            "description": "Old school. Very old school.",
            "critical_success": "The atlas, aged and beloved, leads you perfectly. Mum smiles for the first time in an hour and calls you 'my clever one'.",
            "success": "You navigate neatly and everyone is impressed. Dad pretends to be too.",
            "mild_success": "You get there, but only by treating the motorway as a suggestion.",
            "mild_failure": "You hold the atlas upside down for ten minutes. It turns out everyone else was too polite to say.",
            "failure": "The atlas is from 1987. A road you'd like to use is now a shopping centre.",
            "critical_failure": "The atlas turns out to be a children's one. The route runs through a magic forest and past a dragon.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "success": "As a fellow driver you're taken seriously. You navigate neatly and Dad pretends to be impressed too.",
                    "mild_failure": "You suggest a gear change while you're at it. You are now walking the last mile.",
                    "failure": "The atlas is from 1987 and you insist you've driven that road. You haven't. It's a shopping centre.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
        },
        {
            "label": "Pull over and have a snack",
            "description": "Nobody can argue with a good flapjack.",
            "critical_success": "Over the flapjacks everyone calms down, makes up and sings a song. You arrive late and happy, and your cousin has saved you some food.",
            "success": "A snack break helps. The row dissolves into laughing at the sat nav's voice.",
            "mild_success": "The snack helps a bit. The sat nav is still muttering.",
            "mild_failure": "You pull over on a verge with a cow. It's a nice picnic, but you're now very late.",
            "failure": "The snack is a bad idea. Dad eats the last flapjack and the row starts again.",
            "critical_failure": "You pull over in the wrong place and a farmer asks you politely, but firmly, to leave.",
            "checks": {"happiness": 1, "stress": -1},
            "failure_effects": {"money": "-XS"},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Take the wheel yourself",
            "description": "Everyone out of the front.",
            "conditions": {"experiences": ["driving"]},
            "critical_success": "You drive, Dad naps, Mum speaks again and the sat nav says 'well done' in a tone nobody has ever heard from it.",
            "success": "You drive the rest of the way and arrive early. Peace in the family.",
            "mild_success": "You get there, with only one go round a ring road.",
            "mild_failure": "Dad offers advice every four seconds until you give the wheel back.",
            "failure": "The sat nav starts on you instead.",
            "critical_failure": "You take Dad's short cut, to show him. You show him a ditch.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+S", "stress": "+S"},
        },
    ],
}
