# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   travel_marrow_subjects [travel_mishaps/marrow_subjects.py]: wave_like_royalty on a big win (in 6 to 15 days)
# --- End of story links ---

# The Accidental Parade

EVENT = {
    "id": "travel_accidental_parade",
    "title": "The Accidental Parade",
    "description": (
        "Lost in a foreign city, you turn a corner and walk straight "
        "into the middle of the annual Festival of the Holy Marrow. "
        "The crowd roars. Someone puts a sash on you.\n\n"
        "You are now, apparently, at the front of the parade, directly "
        "behind a six-metre papier-mâché vegetable."
    ),
    "options": [
        {
            "label": "Wave like royalty",
            "description": "Commit fully to whatever this is.",
            "critical_success": "You're crowned Marrow Monarch for life. Every year they carve your face into a marrow, and strangers leave you vegetables.",
            "success": "The crowd adores you. By the end of the route you have been crowned Marrow Monarch and given the key to the city. It's a big wooden marrow.",
            "mild_success": "The crowd likes you, but you're made Deputy Marrow, which mostly means carrying the giant vegetable's watering can.",
            "mild_failure": "You wave a bit too hard and hit a trombonist in the face. The parade carries on, slightly off-key.",
            "failure": "You wave so enthusiastically that you knock the head off the papier-mâché marrow. A silence falls. Old women weep.",
            "critical_failure": "Your sash snags on the marrow float and drags you the length of the route, over the cobbles and off the end of the pier. The marrow takes a bow. You don't come up.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "allot_weigh_in", "outcome": "big_win"}]},
                    "success": "Somebody recognises the winner of a marrow show. By the end of the route you are Marrow Monarch, with a big wooden key to the city.",
                    "failure": "You wave like a champion marrow grower and knock the head off the papier-mache marrow. Old women weep.",
                }
            ],
            "deadly": "Dragged to their doom by a marrow float",
        },
        {
            "label": "Do a dance routine",
            "description": "You know about four moves. Use them all.",
            "critical_success": "Your four moves become the national dance. A statue of you mid-move goes up in the square and you're invited back every year.",
            "success": "Your interpretive 'dance of the hungry gardener' goes viral. The festival makes it the official dance. Children learn it in schools.",
            "mild_success": "The crowd cheers your first three moves. The fourth goes wrong, but they assume it's the comedy bit.",
            "mild_failure": "You run out of moves halfway down the street and start repeating them. The crowd begins calling out the steps, with a hint of pity.",
            "failure": "You pull a muscle in the first ten seconds and finish the parade being carried on the float, propped up next to the marrow like a second, sadder vegetable.",
            "critical_failure": "You trip over the float, land on the marrow and burst it. Seeds rain down on the crowd. They call it a terrible omen. For you.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "health": "+S", "social": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "You juggle three marrows while you dance. It goes viral, and the festival makes it the official routine.",
                    "failure": "You try the dance with marrow juggling, pull a muscle in ten seconds and finish on the float.",
                }
            ],
        },
        {
            "label": "Quietly slip away",
            "description": "Duck down a side street when no one's looking.",
            "critical_success": "You vanish down a side street and find your hotel, a lovely café and a street sign that finally makes sense. Best afternoon of the trip.",
            "success": "You slip away unnoticed and find your hotel. Also a really nice ice cream shop.",
            "mild_success": "You get away, but you're still wearing the sash. Everyone you pass bows. It's flattering, and very slow.",
            "mild_failure": "You slip away, straight into a different parade going the other way. It's for a turnip.",
            "failure": "The crowd thinks you are part of the act and follows you. The parade now goes through a launderette, a car park and your hotel lobby.",
            "critical_failure": "You slip into what turns out to be the marrow's dressing room. You're chased through town by twelve people in vegetable costumes.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Sell the sash online",
            "description": "It looks official. It must be worth something.",
            "critical_success": "A museum buys the sash for a fortune and labels it with your name as 'Generous Donor'. The festival sends you a lifetime pass.",
            "success": "The sash turns out to be a 300-year-old ceremonial relic. A collector pays a fortune for it, then gives it back to the festival with a nice note.",
            "mild_success": "The sash sells for a modest sum to a collector who thinks it's from a different festival. You don't correct them.",
            "mild_failure": "The sash sells for 50p plus £4 postage, and the buyer leaves you one star for 'smelling of marrow'.",
            "failure": "The sash is from a pound shop. The festival committee finds your listing and bans you from all future vegetable-based celebrations.",
            "critical_failure": "The committee buys the sash back from you for 10p and names you Traitor of the Marrow. Your face is on posters in every shop.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "label": "Judge the marrows like plot 14 taught you",
            "description": "A long tap, a serious face.",
            "conditions": {
                "happened": [
                    {
                        "event": "super_allotment_witch",
                        "option": "become_her_apprentice",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "You whisper a little Latin to the float. The papier-mache marrow grows a foot. The city names a street after you.",
            "success": "Your judging is so expert that the elders carry you to the prize table and feed you until dark.",
            "mild_success": "You pick a winner. Only one family is upset, and they're upset politely.",
            "mild_failure": "You use the Latin for beans on a marrow. The marrow is unmoved and so is the crowd.",
            "failure": "You declare the sacred marrow 'a bit woody'. You are walked briskly out of the parade.",
            "critical_failure": "The float sprouts, live, down the high street. The festival is cancelled and your name is taken.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
