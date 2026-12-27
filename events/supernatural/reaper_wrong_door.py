# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   super_reaper_returns [supernatural/reaper_returns.py]: invite_him_in_for_a_cuppa on a win (in 6 to 20 days)
# --- End of story links ---

# The Reaper Knocks at the Wrong Door

EVENT = {
    "id": "super_reaper_wrong_door",
    "title": "The Reaper Knocks at the Wrong Door",
    "description": 'There\'s a knock at the door. A tall figure in a black cloak stands on your step, holding a scythe and a clipboard. He checks the clipboard. He checks the number on your door.\n\n"Ah," says Death. "Sorry. Is this forty-two? I\'m looking for a Mr Henderson."',
    "options": [
        {
            "label": "Challenge him to a game of snap",
            "description": "For a few extra years. Why not?",
            "critical_success": 'You win, fair and square. Death laughs, writes something on the clipboard and says, "See you much later."',
            "success": 'You win. Death is a good sport and leaves you his business card "for emergencies".',
            "mild_success": "You draw. Death shrugs and says he'll call it even. You feel oddly healthier.",
            "mild_failure": "You lose, but Death says he's only here for Henderson. Your hands won't stop shaking.",
            "failure": 'You lose badly. Death takes a little bit of your health "as a deposit".',
            "critical_failure": "You lose. Death looks at the clipboard, sighs and crosses out Henderson.",
            "checks": {"intelligence": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"health": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Lost a game of snap to Death himself",
        },
        {
            "label": "Give him directions",
            "conduct": "kind",
            "description": "Forty-two is three doors down.",
            "critical_success": "Death is so grateful for the clear directions he leaves you a little silver token that seems to make you luckier.",
            "success": "Death thanks you politely and glides off. You don't watch where he goes.",
            "mild_success": "You give directions, but they're slightly wrong. Death comes back later, a bit annoyed.",
            "mild_failure": "You point at forty-two. Mr Henderson waves at you through the window. You feel terrible.",
            "failure": "Death gets lost and comes back three times. He's starting to think it's you after all.",
            "critical_failure": "You give him your own address by mistake. He looks at the clipboard. He looks at you. He writes something down.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "critical_success_sets": {"flags": ["item_deaths_silver_token"]},
        },
        {
            "label": "Invite him in for a cuppa",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["declared_dead"],
                    },
                    "success": "Death enjoys his tea. 'I've got you down here as already done,' he says, frowning. 'Paperwork.' You agree it's shocking.",
                    "mild_success": "He checks his clipboard, finds you officially dead, then officially not, and needs another cup.",
                    "failure": "Death stays for hours trying to work out whether you count. It's the dead-or-alive business all over again.",
                },
            ],
            "description": "He looks like he's had a long day.",
            "critical_success": "Death has a lovely time, tells you about his holidays and promises to come for you last of all.",
            "success": "Death enjoys his tea and a chat about the weather. He takes two sugars. He's nicer than you'd think.",
            "mild_success": "Death has a cup of tea, but everything in the room wilts a bit while he's there.",
            "mild_failure": "Death drinks the tea and the milk goes off. And the bread. And your houseplant.",
            "failure": "Death stays for hours. You lose track of time and a fair bit of your will to live.",
            "critical_failure": "Death gets comfortable and moves into the spare room. He's very tidy, but the cold is unbearable.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Pretend you're not in",
            "conduct": "selfish",
            "description": "Duck behind the sofa.",
            "critical_success": 'He gives up and leaves a card: "Sorry I missed you. Not today then!". You frame it.',
            "success": "He knocks twice more and leaves. Your heart takes an hour to calm down.",
            "mild_success": 'He leaves, but slips a leaflet through the letterbox: "Have you thought about your funeral?"',
            "mild_failure": "He waits outside for a whole afternoon. You miss your dinner.",
            "failure": "He looks through the letterbox. Right at you. He waves.",
            "critical_failure": 'He comes in through the wall and sits behind the sofa with you. "I\'ll wait," he says.',
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Show him your death certificate",
            "description": "According to the council, he's already been.",
            "critical_success": "He reads it twice, apologises profusely and tears a page out of the clipboard. You have no idea what was on it, and feel fantastic.",
            "success": "'Oh, you've been done,' he says, and goes off to find Henderson.",
            "mild_success": "He says it's a copy, but he'll let it go.",
            "mild_failure": "He wants to check it with head office. He waits in the hall.",
            "failure": "It's out of date. He tuts and takes a little of your health for the trouble.",
            "critical_failure": "He stamps it VOID, looks at you thoughtfully and says he'll be in touch.",
            "conditions": {
                "experiences": ["declared_dead"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-L",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
        },
    ],
}
