# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ascent_the_great_disagreement [humble_ascent/ascent_the_great_disagreement.py]: any option (in 1 to 2 days)
# --- End of story links ---

# The Humble Ascent, the end. Every result clears the ascent_ flags.
# The Greater Llama is never confirmed: something bleats, far off.

CLEAR = [
    "-ascent_showy",
    "-ascent_unremarkable",
    "-ascent_friend",
    "-ascent_grudge",
    "-ascent_ally",
    "-ascent_sore",
    "-ascent_secret",
    "-ascent_blabbed",
    "-ascent_trusted",
]

JOINED = {"flags": ["member_cult", "llama_follower"], "rep": {"cult": "+2"}}

EVENT = {
    "id": "ascent_ascent_night",
    "title": "Ascent Night",
    "description": "Everyone climbs the hill behind the hall, which takes a while, as it's very modest and hard to find in the dark.\n\nThe little bell sits on a beige cushion with the sock still in it. The elders have decided not to decide. Thirty hoods turn to you.",
    "faction": "cult",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [{"event": "ascent_the_great_disagreement", "in_days": [1, 2]}],
    "conditions": {"form": "human", "flags": ["llama_follower"]},
    "options": [
        {
            "label": "Take out the sock and ring it",
            "description": "Once. Properly.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "sets": JOINED,
            "choice_sets": {"flags": CLEAR},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_grudge"]},
                    "success": "One clear note. Far off, something bleats. Some say sheep. Bartholomew, who remembers your night, won't say. The flock takes you in.",
                },
                {
                    "conditions": {"flags": ["ascent_showy"]},
                    "success": "One clear note, and for once you don't show off about it. Far off, something bleats. Some say sheep. You're one of the flock.",
                },
            ],
            "critical_success": "The note goes on and on. Far off, something bleats. Nobody can agree what, and nobody minds. You're one of the flock, and they give you the sock.",
            "success": "One clear note. Far off, something bleats. Some say sheep, some say a gate, some say nothing at all. You're one of the flock.",
            "mild_success": "A shy sort of ting. Something far off may have bleated back. It's enough: you're one of the flock.",
            "mild_failure": "You ring it so hard that the clapper sticks. Not a sound. The flock thinks you should wait another year, or another life.",
            "failure": "It clangs like a dustbin. Far too showy. The Ascent is over, and you stay as you were.",
            "critical_failure": "The bell flies off the handle and rolls down the hill in the dark. There's no Ascent for anybody tonight.",
        },
        {
            "label": "Ring it with Sister Ottoline",
            "description": "One hand each. No boasting.",
            "conditions": {"flags": ["ascent_ally"]},
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": JOINED,
            "choice_sets": {"flags": CLEAR},
            "critical_success": "You ring as one. Far off, something bleats, and Ottoline has nothing to say for a full minute. You're both of the flock.",
            "success": "A good small ring between you. Something bleats, far off. You can't agree what. You're both taken into the flock.",
            "mild_success": "You ring on slightly different beats. Possibly something bleats. You're both in.",
            "mild_failure": "Each of you waits, humbly, for the other to start. Dawn comes. No Ascent.",
            "failure": "She announces how quietly she's ringing. The elders call the whole thing off.",
            "critical_failure": "You both pull and the handle comes off. You go down the hill no higher than you came up.",
        },
        {
            "label": "Leave the sock in",
            "description": "Some questions are humbler unanswered.",
            "conditions": {"flags": ["ascent_trusted"]},
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": JOINED,
            "choice_sets": {"flags": CLEAR},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_grudge"]},
                    "success": "You lay the bell down, sock and all. Both sides sigh with relief. Even Bartholomew, who's had words with himself about you, hums. You're one of the flock.",
                }
            ],
            "critical_success": "You tuck the sock in a little more snugly. It's the humblest thing ever done on that hill, and they take you in with tears.",
            "success": "You lay the bell down, sock and all. Both sides sigh with relief, having each been right. You're one of the flock.",
            "mild_success": "There's some muttering, then a long hum of agreement. You're one of the flock.",
            "mild_failure": "Half of them say you were too scared. The Ascent is put off for good.",
            "failure": "The wind takes the sock and the bell clanks. It's all most irregular, and you're not taken in.",
            "critical_failure": "You make a fine speech about leaving it in. A fine speech. They're appalled.",
        },
        {
            "label": "Let someone else decide",
            "description": "Who are you to choose?",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "sets": JOINED,
            "choice_sets": {"flags": CLEAR},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_sore"]},
                    "failure": "You pass it to the nearest hood. It's Sister Ottoline, who hasn't forgotten. She decides that you're not humble enough.",
                },
                {
                    "conditions": {"flags": ["path_llama_top"]},
                    "success": "A Keeper who won't ring! They're so struck that the eldest does it for you. Something bleats, far off. You're taken into the flock.",
                },
            ],
            "critical_success": "You hand the bell to the smallest, shyest person there, who rings it perfectly. Something bleats, far off. You're taken into the flock first.",
            "success": "You pass it to your neighbour, who passes it on, all night. It's the humblest Ascent on record. You're one of the flock.",
            "mild_success": "Someone rings it, eventually. Something may have bleated. You're taken in.",
            "mild_failure": "Nobody else will decide either. You all go home as you were.",
            "failure": "The person you choose resigns on the spot, and they say it's your fault. No Ascent for you.",
            "critical_failure": "You give it to Bartholomew. He eats the sock and walks off, and the night is called off.",
        },
        {
            "label": "Ring it as Keeper",
            "description": "You've had your hands on this bell before.",
            "conditions": {"flags": ["path_llama_top"]},
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
            "sets": JOINED,
            "choice_sets": {"flags": CLEAR},
            "critical_success": "Sock out, wrist just so. Far off, something bleats, twice. You've never heard twice. You're taken into the flock, sock in pocket.",
            "success": "Sock out. You know just how to hold it. Something bleats, far off, and nobody can agree what. You're one of the flock.",
            "mild_success": "A good small ring, and perhaps an answer. You're one of the flock.",
            "mild_failure": "Without the sock it's a different bell altogether. You fumble it, and the moment passes.",
            "failure": "It clangs. A Keeper should know better, say the hoods. No Ascent.",
            "critical_failure": "The clapper drops out into the dark. You spend Ascent Night on your knees looking for it.",
        },
        {
            "label": "Slip away with Bartholomew",
            "description": "Neither of you wants the fuss.",
            "conditions": {"flags": ["ascent_friend"]},
            "checks": {"fitness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "choice_sets": {"flags": CLEAR},
            "failure_sets": {"flags": ["wanted_cult"], "rep": {"cult": "-3"}},
            "critical_success": "You're eating chips together at the bottom before they notice. He's home by morning, and nobody's the wiser. Far off, something bleats. He ignores it.",
            "success": "You both tiptoe off, have a lovely walk and get him home by morning. No Ascent, and no regrets.",
            "mild_success": "He stops at every gate, but you get clean away, and drop him back at dawn.",
            "mild_failure": "He hums. Thirty hoods turn. 'Llama thief!' They're after you now.",
            "failure": "You're halfway down when the whole flock sets off behind you, slowly. They're hunting you now.",
            "critical_failure": "He sits on you at the bottom of the hill and waits for them. You wriggle free, and the flock is now hunting you.",
        },
    ],
}
