# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_sausage_parcel [post_office/sausage_parcel.py]: offer_it_the_rest_of_the_sausages on a win (in 6 to 15 days), if its conditions hold
# --- End of story links ---

# Something in the Woods

EVENT = {
    "id": "wolf_bitten",
    "conditions": {"form": "human"},
    "weight": 1.6,
    "once": True,
    "title": "Something in the Woods",
    "description": (
        "You're camping. It's a full moon. Something very large and very hairy is digging through your cool box, eating your sausages.\n\nIt looks up at you. Its eyes glow. It has mustard on its chin."
    ),
    "options": [
        {
            "label": "Offer it the rest of the sausages",
            "description": "Make peace with meat.",
            "critical_success": "It eats the sausages, licks your hand without any teeth and leaves a neatly wrapped pine cone as a thank-you. You stay entirely, happily human.",
            "success": "It takes the sausages, nods politely and runs off into the night. You keep your sleeping bag and stay human.",
            "mild_success": "It takes the sausages and leaves you unbitten, but it also takes your sleeping bag. It's a long, cold, human night.",
            "mild_failure": "It takes the sausages and gives you the tiniest nip on the thumb, barely a scratch. By the next full moon you're a werewolf anyway, just a smaller one.",
            "failure": "It takes the sausages and, as a thank-you, gives you a friendly little nip. You feel strangely hairy by morning.",
            "critical_failure": "It wants more sausages. You have none. It bites you out of sheer disappointment. You're a werewolf now, and you smell faintly of mustard forever.",
            "checks": {"social": 1, "stress": -1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_sets": {"form": "werewolf"},
        },
        {
            "label": "Fight it off",
            "description": "With a tent pole.",
            "critical_success": "You swing the tent pole like a legendary knight. The creature flees, dropping a tooth as a souvenir, and the campsite names a shower block after you.",
            "success": "You poke it on the nose. It yelps, looks deeply offended and leaves. You are the bravest camper alive.",
            "mild_success": "You win, but your tent is shredded and you spend the night in a hedge. Still: no bite, no fur, no full moons.",
            "mild_failure": "You land one good blow before it nips your ankle, whimpers an apology and limps off. You're a werewolf now, with a bruise.",
            "failure": "The tent pole snaps. The creature bites you, apologises (somehow) and runs away. Your eyebrows are growing fast.",
            "critical_failure_effects": {"health": -25, "happiness": -15},
            "critical_failure": "You trip over a tent rope and hit yourself with the tent pole. It bites you, mainly out of pity. You wake up hairy, sore and very embarrassed.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "money_lost": {"mild_success": "-S"},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -20},
            "failure_sets": {"form": "werewolf"},
        },
        {
            "label": "Ask to join the pack",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_werewolf"], "form": ["human"]},
                    "success": "Its eyebrows seem to ask, 'Back again?' One gentle bite and you wake at sunrise, naked in the same sort of field, feeling incredible.",
                    "failure": "It sniffs you, remembers that you gave up last time and laughs. You go home, unbitten and a little hurt.",
                },
            ],
            "description": "It looks like it's having a great time.",
            "critical_success": "It bites you, howls a welcome, and the whole pack turns up to throw you a party. You're a werewolf with fifteen new friends.",
            "success": "It considers you, then gently bites your arm. You wake up at sunrise, naked in a field, feeling incredible. You're a werewolf now.",
            "mild_success": "It bites you, but it isn't keen. You're a werewolf now, and the pack lets you in for a trial period, which mostly means fetching sticks.",
            "mild_failure": "It sniffs you all over, then wanders off. You stay human, with a clear feeling that you've been politely told no.",
            "failure": "It laughs at you. A werewolf laughing is a terrible sound. You go home, unbitten and a little hurt.",
            "critical_failure": "It laughs so hard it falls over, then howls for the rest of the pack to come and laugh too. They do, all night. You stay human and very embarrassed.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"form": "werewolf"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Zip up the tent and hide",
            "description": "It can't get you if you can't see it.",
            "critical_success": "You hear munching and footsteps fading away. In the morning your cool box has been washed up and restocked with better sausages.",
            "success": "You hear munching, a burp and footsteps fading away. In the morning, your cool box has been neatly washed up.",
            "mild_success": "It leaves, but not before using your tent as a scratching post. You're unbitten, unhurt and the owner of a tent with no walls.",
            "mild_failure": "It sniffs around the tent all night, breathing heavily on the zip. It never comes in. You never sleep.",
            "failure": "It decides your tent looks cosy and climbs in. You spend the night cuddling a werewolf. It doesn't bite. Probably.",
            "critical_failure": "It climbs in, snores, takes up all the sleeping bag and steals your pillow. At dawn it licks your face goodbye. It doesn't bite, but you'll never camp again.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"mild_success": "-S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say you've seen odd things before",
            "key": "tell_it_you_ve_met_your_share_of_odd_things",
            "description": "Stay calm. You've seen a flying saucer.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "It's so interested in the saucer that it forgets to bite, and you swap stories till sunrise. It leaves you the mustard.",
            "success": "You talk about the Moon. It gets emotional about the Moon and wanders off, sniffing.",
            "mild_success": "It listens politely and takes the sausages as a fee.",
            "mild_failure": "It doesn't care for the Moon being brought up. It growls all night.",
            "failure": "It asks for a lift. When you say no, it gives you a sulky nip.",
            "critical_failure": "'Take me there,' it says, and bites you to agree the deal.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15},
            "failure_sets": {"form": "werewolf"},
        },
        {
            "label": "Shout 'Oi!' again",
            "description": "It worked on the last thing at your tent.",
            "critical_success": "It's so startled that it drops your sausages and a wallet with something in it, and never looks back.",
            "success": "It runs. You're very good at this now.",
            "mild_success": "It backs off, taking one sausage for its trouble.",
            "mild_failure": "Your voice cracks. It laughs, and eats slowly while looking at you.",
            "failure": "It takes this personally and gives you a nip.",
            "critical_failure": "It shouts back. Then it bites.",
            "conditions": {
                "happened": [
                    {
                        "event": "camp_something_unzipping",
                        "option": "burst_out_with_a_torch",
                        "outcome": "success",
                    },
                ],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_sets": {
                "form": "werewolf",
            },
        },
    ],
}
