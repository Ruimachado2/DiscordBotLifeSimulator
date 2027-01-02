# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_poet_laureate_card [celebrity_encounters/after_celeb_poet_laureate_card.py]: buy_her_the_card_with_the_dog_on_it on a loss (in 2 to 8 days)
#   after_celeb_poet_laureate_card_well [celebrity_encounters/after_celeb_poet_laureate_card_well.py]: buy_her_the_card_with_the_dog_on_it on a win (in 2 to 8 days)
# --- End of story links ---

# The Poet Laureate and the Birthday Card

EVENT = {
    "id": "celeb_poet_laureate_card",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Poet Laureate and the Birthday Card",
    "description": (
        "In the card aisle of the newsagent, Ottoline Marsh, the Poet Laureate (the country's official poet), is holding two birthday cards and crying softly. She has written six hundred sad poems and none, she says, about a fortieth birthday.\n\n'Help me,' she says. 'It has to rhyme with Gary.'"
    ),
    "options": [
        {
            "label": "Offer a rhyme",
            "description": "'Hilary'? 'Scary'? 'Hairy'?",
            "critical_success": "Your rhyme is so perfect she writes it in the card, gets it printed and shares the money from it with you.",
            "success": "She cries with joy, writes 'Gary, you're not scary' and thanks you by name.",
            "mild_success": "Your rhyme is a bit rough, but she says it is honest at heart and uses half of it.",
            "mild_failure": "She says your word does not really rhyme, and gently asks you to leave the poetry to her.",
            "failure": "Your suggestion ('Barry') isn't a rhyme at all. She is quiet for a very long minute.",
            "critical_failure": "Your rhyme is rude. She reads it out, loudly, to the whole shop, and quietly takes notes.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rebel_storm_poetry"}]},
                    "success": "You wrote stormy sad poems as a teenager, and it all comes back to you. You offer 'Gary, you're not scary'. She cries with joy and thanks you.",
                    "mild_success": "You remember your stormy teenage poems and use only the mildest bit. She says it is honest at heart.",
                    "failure": "Your old teenage poetry comes pouring out, mostly about the sea and nobody understanding you. She is quiet for a very long minute.",
                },
            ],
        },
        {
            "label": "Suggest a plain card",
            "description": "Just sign it. 'Happy Birthday, Gary.'",
            "critical_success": "She is so struck by the simplicity that she calls it the best poem of the year. It goes on a mug.",
            "success": "She nods slowly, writes the plain words and says it is 'devastating'. You feel quite clever.",
            "mild_success": "She does it, though she adds a small sad note about getting older.",
            "mild_failure": "She takes the advice, then adds forty-two sad lines anyway.",
            "failure": "She says plain words are the enemy of art and walks off angrily to the greetings cards.",
            "critical_failure": "She gets so furious that she writes a poem about you, then reads it out in the newsagent. It is not kind.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Buy her the card with the dog on it",
            "description": "Shut up and buy the dog card.",
            "critical_success": "The dog card makes her laugh until she cries, and she signs it 'to a dog, from a poet'. Gary frames it.",
            "success": "She loves the dog. She pays for it and gives you a quick thank-you and a pat on the arm.",
            "mild_success": "She grudgingly accepts the dog card and says art is dead, but smiles.",
            "mild_failure": "The dog card turns out to be for a retirement. She buys it anyway and is quietly disappointed.",
            "failure": "The card says 'Sorry for your loss' on the inside. You paid for it before checking.",
            "critical_failure": "You buy the wrong card, and the dog turns out to be dead on the front. She weeps and the cashier steps in.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Ask for a poem about yourself",
            "description": "A poem written just for you.",
            "critical_success": "She writes you a beautiful poem on the back of a shop receipt. You are rather touched and a little famous.",
            "success": "She writes four lines about your shoes, and it is oddly the loveliest thing you've ever been given.",
            "mild_success": "She scribbles two lines, one of which rhymes. You take what you can get.",
            "mild_failure": "She writes about a man who might be you and might be a lamp post.",
            "failure": "The poem is about your regrets. All of them. It is quite long.",
            "critical_failure": "She reads your poem out in an actor's voice, and the whole aisle learns your secret shame about biscuits.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
