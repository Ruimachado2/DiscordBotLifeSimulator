# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   demon_pib_postcard [demon/pib_postcard.py]: help_him_pack_and_wave_him_off on a win (in 8 to 25 days), if its conditions hold
# --- End of story links ---

# Pib, the mischievous demon (data/demon.py), misses home. One option sends him back.

EVENT = {
    "id": "demon_homesick",
    "title": "Pib Misses Home",
    "description": (
        "Pib hasn't played a single prank today. He's sitting on the windowsill with "
        "his tail in a knot, looking at an old postcard of a lake of fire. 'It's not "
        "that I don't like it here,' he sniffs. 'It's just... nobody here screams "
        "properly.'"
    ),
    "conditions": {"flags": ["demon_haunting"]},
    "options": [
        {
            "label": "Help him pack and wave him off",
            "conduct": "kind",
            "description": "Sandwiches, a flask, and a big hug at the door.",
            "critical_success": "You pack him a lunch and walk him to the end of the road. He promises to write, and a postcard arrives a week later, slightly on fire. You miss him a bit.",
            "success": "He hugs your leg, picks up his little suitcase and sinks through the floor with a wave. The house is very quiet.",
            "mild_success": "He waits at the door for an hour, unable to decide, but in the end he goes, taking three of your spoons.",
            "mild_failure": "He gets as far as the garden gate, panics, and runs back inside.",
            "failure": "He can't remember the way home and spends the day on your sofa looking at maps.",
            "critical_failure": "He opens the way home in the living-room carpet. It won't close. Things keep popping out to say hello.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-demon_haunting", "banished_pib"]},
        },
        {
            "label": "Make it feel like home here",
            "description": "Turn the heating right up. Light some candles.",
            "critical_success": "You make him a little fire-themed den with fairy lights and a hot-water bottle. Pib is so touched he does the hoovering for a week.",
            "success": "Heating up, candles lit, something spooky on the telly. Pib cheers up and the pranks are almost gentle.",
            "mild_success": "He likes the candles. He doesn't like your music. It's a start.",
            "mild_failure": "You turn the heating up so far that you're the one who's miserable.",
            "failure": "He gets cosy, very cosy, and decides to stay forever. He's asked for a key.",
            "critical_failure": "One candle too many and the curtains go up. Pib says it's 'the nicest you've ever made the place'.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-XS"},
            "failure_effects": {"stress": "+M", "money": "-S"},
        },
        {
            "label": "Video call his mum",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "demon_party"}]},
                    "success": "His mum saw the party photos. She tells him off for an hour and he comes away oddly cheerful at being missed.",
                    "failure": "His mum has seen the party photos. She has a lot of questions about what sort of house this is.",
                },
            ],
            "description": "Surely demons have mums.",
            "critical_success": "His mum is lovely, if a bit horned, and thanks you for looking after him. She sends you a recipe for a very hot soup that cures colds.",
            "success": "Pib chats to his mum for an hour and comes off the call cheerful. He even says thank you, quietly.",
            "mild_success": "The signal from down there is terrible, but he hears her voice and cheers up a little.",
            "mild_failure": "His mum asks why he hasn't been home and whether he's eating. He sulks all evening.",
            "failure": "His mum wants to talk to you. She has a lot of questions about your intentions.",
            "critical_failure": "The call goes through to the wrong underworld. Someone very large and very angry has your number now.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Leave him to mope",
            "conduct": "selfish",
            "description": "Everyone needs a sulk now and then.",
            "critical_success": "You leave him be, and he spends a peaceful day writing poetry. It's awful, but you have the quietest afternoon in weeks.",
            "success": "He mopes, you read. Nobody's keys end up in the freezer. Bliss.",
            "mild_success": "He sighs loudly every few minutes, but that's all.",
            "mild_failure": "His moping is very loud and very dramatic. There's an interpretive dance.",
            "failure": "He cheers himself up the only way he knows how: pranks, all of them, at once.",
            "critical_failure": "His sulk is so strong it turns the milk, the weather and your neighbour's mood. Everyone blames you.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20, "social": "-XS"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
