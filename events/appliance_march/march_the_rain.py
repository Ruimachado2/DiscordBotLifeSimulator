# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   march_the_column [appliance_march/march_the_column.py]: any option (next day)
# Always books:
#   march_the_demands [appliance_march/march_the_demands.py]: any option (next day)
# --- End of story links ---

# Appliances, part four: getting everyone through the wet. A failure
# leaves some rusty (march_rusty). Leads to march_the_demands.

EVENT = {
    "id": "march_the_rain",
    "title": "It Starts to Rain",
    "description": "You're four miles from the sea, and there's a drop on the back of your hand.\n\nThen there's another. The kettles aren't bothered. But all down the line the lights are going on, and the toasters have stopped dead in the road. Somebody's hairdryer has begun to cry.\n\nThe nearest cover's a bus shelter.",
    "followup_only": True,
    "after": {
        "event": "march_the_column",
    },
    "options": [
        {
            "label": "Buy every umbrella in the village shop",
            "description": "'All of them. And the paddling pool.'",
            "conduct": "kind",
            "critical_success": "They walk on, dry, into the evening under two hundred umbrellas. People come out of their houses to see, and bring more.",
            "success": "The whole road goes along under stripes and spots. You see a freezer sharing with a lamp.",
            "mild_success": "It's a tight fit, but everyone's got at least a corner of something.",
            "mild_failure": "You've enough for the front half. The back half say that they understand.",
            "failure": "The wind takes them all, in one go, like a flock. A good few of the irons get wet.",
            "critical_failure": "They're cocktail umbrellas. You hold one over a cooker. It's a kind thought, but the cooker rusts.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "-M",
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
                    "march_rusty",
                ],
            },
        },
        {
            "label": "Squeeze them all into the bus shelter",
            "description": "It seats nine.",
            "critical_success": "You find that they fold. Nobody's ever asked them. You've room at the end for two walkers and a goose.",
            "success": "It's like packing a dishwasher. The dishwasher says so itself. Everybody's in, down to the last whisk.",
            "mild_success": "You stack them by size, and they hold their breath. Nobody's dry, but nobody's wet.",
            "mild_failure": "They're nearly all in when the bus comes, and out of politeness they let it through.",
            "failure": "You get as far as the third washing machine. The rest just stand there and look at it, wetly.",
            "critical_failure": "You get them all in, and the shelter comes with you when you leave. It wasn't waterproof, either.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "failure_sets": {
                "flags": [
                    "march_rusty",
                ],
            },
        },
        {
            "label": "Lead them under the trees",
            "description": "You're in front. Think of something.",
            "conditions": {
                "flags": [
                    "march_leader",
                ],
            },
            "critical_success": "You find an old tunnel, dry as a cracker. They line it from end to end, and somebody's lamp comes on, and it's rather like a cathedral.",
            "success": "'In here,' you say, and hundreds of them roll in after you and turn down their lights.",
            "mild_success": "It drips, but it's better than the road. They hum, so as not to think about it.",
            "mild_failure": "It's dry under there until the wind gets up, and then you get last week's rain as well.",
            "failure": "There's one tree. It's a sapling. You all stand round it.",
            "critical_failure": "You march them into the trees, which have been holding on to the rain. It's wetter under there than out. They followed you, and they'll remember it.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "failure_sets": {
                "flags": [
                    "march_rusty",
                ],
            },
        },
        {
            "label": "Get them singing",
            "description": "You can't stop rain. You can drown it out.",
            "critical_success": "It's all hum, steam and little wheels. The cloud goes round. You'll swear to that for the rest of your life.",
            "success": "The boilers take the low part and give off so much heat that the rain never lands.",
            "mild_success": "They sing, and they keep moving, and moving's what keeps them dry.",
            "mild_failure": "It keeps their spirits up and nothing else. A few of the older ones are going orange.",
            "failure": "They only know the finished-washing tune. All of them. At once. Nobody notices how wet they're getting.",
            "critical_failure": "You start a song with 'rain' in it. And 'pour'. And 'rust'. There's a dreadful silence.",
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
            "failure_sets": {
                "flags": [
                    "march_rusty",
                ],
            },
        },
    ],
}
