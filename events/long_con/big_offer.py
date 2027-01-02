# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   long_con_second_offer [long_con/second_offer.py]: any option except wish_him_well_and_stop_there (in 4 days)
# --- End of story links ---

# The charming stranger, part three: trust him, report him or walk away. The
# truth decides the first two. {con_sign_3} is a true sign of it.

EVENT = {
    "id": "long_con_big_offer",
    "title": "Everything on Sofas",
    "description": "This is the big one, says Mr Sterling. A thousand sofas, a cold winter and a man in the north who owes him a favour. He needs real money, and he needs somebody he can trust. He takes off the hat to ask.\n\n{con_sign_3}\n\nIs he what he says he is?",
    "followup_only": True,
    "once": True,
    "options": [
        {
            "label": "Trust him with it",
            "description": "Put in real money. If he's honest, it pays.",
            "critical_success": "He's back in a month with so much money that he's had to bring it on a sofa. You keep the sofa too. It's still warm.",
            "success": "He was honest all along. It snows for six weeks, everybody wants a sofa, and he brings you your share to the penny.",
            "mild_success": "He was honest all along, if not very good at maths. You get your money back and a decent bit more.",
            "mild_failure": "By morning he's gone. He's left you the map, and the pins in it spell SORRY.",
            "failure": "By morning he's gone, and so has your money. The café owner has never heard of him, or of you.",
            "critical_failure": "He's gone, and so's the money, the chair, the café's chairs and the café.",
            "answer": "honest",
            "conditions": {"money": {"min": 60}},
            "effects": {"money": "+XXL", "happiness": "+M"},
            "failure_effects": {"money": "-XL", "happiness": "-M"},
            "sets": {"flags": ["read_mr_sterling"]},
        },
        {
            "label": "Send for the inspector",
            "description": "If he's a crook, there's a reward.",
            "critical_success": "Inspector Dimmock arrests him in the middle of a sentence. It was a beautiful sentence. The reward comes in a hat, and it's THE hat, stuffed to the brim with notes.",
            "success": "He's wanted in nine towns, for chairs. He holds out his wrists and tips his hat to you. 'Well spotted,' he says. There's a reward.",
            "mild_success": "The inspector arrests the hat first, but gets there in the end. There's a small reward.",
            "mild_failure": "He was honest all along. He explains it all to the inspector, who buys a sofa.",
            "failure": "He was honest all along. He gives you your ten pounds back, though you hadn't asked, and doesn't look at you.",
            "critical_failure": "He was honest all along, and so was his mother, who's come down on the train to meet you.",
            "answer": "crook",
            "critical_success_effects": {"money": 500},
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"happiness": "-M", "stress": 15},
            "sets": {"flags": ["read_mr_sterling"], "rep": {"council": "+2"}},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Shake his hand and walk away",
            "description": "Keep what you've got. You'll never find out.",
            "critical_success": "He bows so low that the hat touches the floor. You never see him again, and you tell the story for the rest of your life.",
            "success": "He shakes it warmly. You count your fingers, and they're all there.",
            "mild_success": "He nods. It's an odd sort of nod. You'll think about it on and off for years.",
            "mild_failure": "You walk away, and wonder. You walk back. He's gone. You walk away again.",
            "failure": "You walk away. All winter, everywhere you go, people seem to have new sofas.",
            "critical_failure": "You walk away into the cake stand.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Offer him a job instead",
            "description": "A proper one. With a desk.",
            "critical_success": "He sits down. Nobody has ever asked him that, he says. He turns it down, but he sends you a card every winter.",
            "success": "He thinks about it for a whole minute. 'I'd miss the hat,' he says.",
            "mild_success": "He laughs, and then he stops, and then he has to go.",
            "mild_failure": "He asks what it pays. You tell him. He pats your arm.",
            "failure": "He takes it, and leaves by lunchtime. It was a nice desk while you had it.",
            "critical_failure": "He accepts, promotes himself twice and lets you go.",
            "conduct": "kind",
            "difficulty": "hard",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
    ],
}
