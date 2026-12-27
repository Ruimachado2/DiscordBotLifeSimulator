# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_baker_the_sponge [cast/baker_the_sponge.py]: find_her_what_she_needs, offer_to_help_bake_it on a win (in 2 to 7 days), if its conditions hold
# --- End of story links ---

# The neighbour at number 14 comes round to borrow something alarming.

# Not while the aliens may be holding her (events/street_war/war_hostage.py).
NOT_IN_ORBIT = [{"event": "war_hostage", "within_days": 3}]

EVENT = {
    "id": "cast_baker_borrowing",
    "title": "Could I Borrow a Cup of Something?",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"cast": {"baker": "unmet"}, "not_happened": NOT_IN_ORBIT},
    "description": "{baker} from number 14 is at the door, floury to the elbows. 'You wouldn't have a blowtorch?' she says. 'Or a car jack. Or about nine feet of drainpipe. It's for a sponge.'",
    "options": [
        {
            "label": "Find her what she needs",
            "description": "There's a lot of stuff in the cupboard.",
            "critical_success": "You turn up all three. {baker} is overcome, and the sponge that results is spoken of on this street for weeks. You get the first slice.",
            "success": "You find a drainpipe. {baker} says that'll do nicely and returns with cake.",
            "mild_success": "You find a very small blowtorch. She takes it, politely, and brings back a very small cake.",
            "mild_failure": "You find a torch, not a blowtorch. She takes it anyway and you never see it again.",
            "failure": "The drainpipe turns out to be attached to something. There is a bill.",
            "critical_failure": "The blowtorch goes off in the hallway. {baker} says the doormat was on its way out anyway, but you're paying for it.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "sets": {"cast": {"baker": "+2"}},
            "failure_sets": {"cast": {"baker": "+1"}},
        },
        {
            "label": "Offer to help bake it",
            "description": "Somebody has to hold the drainpipe.",
            "critical_success": "You turn out to have a gift. {baker} goes quiet, then gives you her second-best wooden spoon.",
            "success": "The sponge is a triumph and you only lose one eyebrow hair.",
            "mild_success": "You're allowed to stir. You stir well, under supervision.",
            "mild_failure": "You open the oven early. {baker} closes it again, and her face with it.",
            "failure": "The sponge collapses. She says it isn't your fault in a way that means it is.",
            "critical_failure": "The sponge sets like concrete with the spoon in it. Her spoon.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"baker": "+2"}},
            "failure_sets": {"cast": {"baker": "-1"}},
        },
        {
            "label": "Ask what it's really for",
            "description": "Nine feet of sponge?",
            "critical_success": "{baker} is delighted to be asked. You hear the whole plan, the rivals and who on the street is using packet mix.",
            "success": "{baker} explains over the fence for an hour. You're now extremely well informed about number 9.",
            "mild_success": "{baker} tells you half of it and taps her nose for the rest.",
            "mild_failure": "{baker} asks who wants to know. You say you do. It isn't enough.",
            "failure": "{baker} decides you're a spy and takes her request elsewhere.",
            "critical_failure": "{baker} tells the whole street you've been trying to steal her recipe.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "sets": {"cast": {"baker": "+1"}},
            "failure_sets": {"cast": {"baker": "-2"}},
        },
        {
            "label": "Say you haven't got any of that",
            "description": "Which is probably true.",
            "critical_success": "{baker} is so pleased to meet someone sensible that she bakes you a normal-sized cake.",
            "success": "{baker} says never mind, and leaves you a scone for your trouble.",
            "mild_success": "{baker} peers past you into the hall, sighs and wishes you good day.",
            "mild_failure": "{baker} can see a drainpipe from where she's standing.",
            "failure": "{baker} tells the next three houses that you're tight with your drainpipes.",
            "critical_failure": "{baker} takes it personally. Your name is now a word for meanness at number 14.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"baker": "+1"}},
            "failure_sets": {"cast": {"baker": "-1"}},
        },
        {
            "label": "Lend her your whole kitchen",
            "description": "Island, fancy tap and all.",
            "conditions": {
                "flags": [
                    "item_kitchen",
                ],
            },
            "critical_success": "She bakes there all afternoon, weeps over the sparkling tap and leaves you the finest sponge ever made on this street.",
            "success": "A triumph of a sponge, and she leaves half behind as rent.",
            "mild_success": "She says your oven runs hot, but the cake is nice.",
            "mild_failure": "There's flour in places you didn't know you had.",
            "failure": "She leaves the self-closing drawer full of batter.",
            "critical_failure": "Something nine feet long won't come out of your oven, and you pay to have the door refitted.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "baker": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                },
            },
        },
    ],
}
