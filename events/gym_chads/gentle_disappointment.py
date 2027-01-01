# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_gym_chads_gentle_disappointment [gym_chads/after_gym_chads_gentle_disappointment.py]: say_you_ve_been_busy on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Trouble: the gym chads dislike the character (standing -4 or less). They are still nice about it.

EVENT = {
    "id": "gym_chads_gentle_disappointment",
    "title": "We're Not Angry, We're Just Sad",
    "description": (
        "You arrive at the gym to find a circle of bodybuilders waiting for you. Nobody is "
        "shouting. Everyone is holding a tissue.\n\n"
        '"We just wanted to say," says Winston, in a trembling voice, '
        '"that we thought we had something special. And we\'re a bit hurt."'
    ),
    "conditions": {"flags": ["item_gym"], "rep": {"gym_chads": {"max": -4}}},
    "weight": 2,
    "options": [
        {
            "label": "Apologise sincerely",
            "description": "Eat a bit of humble pie. They'll bring a plate.",
            "critical_success": "You apologise so well that every chad cries and a group hug forms. Winston gives you his spare vest and they all say it's forgotten.",
            "success": "You say sorry. They nod slowly, and Desmond hands you a flapjack as a peace offering.",
            "mild_success": "They accept your apology, but ask you to 'do better' in a hushed voice. It hurts more than shouting.",
            "mild_failure": "You apologise but get the names wrong. They say 'it's Desmond' very gently.",
            "failure": "Your apology goes on too long and by the end they're comforting each other, not you.",
            "critical_failure": "You apologise to the wrong group of bodybuilders and are enrolled in a seminar on forgiveness.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "sets": {"rep": {"gym_chads": "+2"}},
        },
        {
            "label": "Bring snacks to make amends",
            "description": "Cakes, flapjacks, a very large fruit bowl.",
            "critical_success": "The snacks are perfect and the chads weep with joy. A banner is unfurled: WE LOVE YOU REALLY.",
            "success": "They fall on the snacks like happy bears. The air gets warmer, and so do the hugs.",
            "mild_success": "They eat the snacks and say 'thanks' in a small voice. It's a start.",
            "mild_failure": "You bring the wrong kind of flapjack. It's a long, quiet afternoon of misunderstandings.",
            "failure": "The snacks contain nuts. Bernadette is allergic. Everyone is understanding, but the ambulance is a lot.",
            "critical_failure": "The snacks are, for some reason, dog treats. The chads eat them politely, to spare your feelings, and are ill for a day.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"gym_chads": "+1"}},
        },
        {
            "label": "Say you've been busy",
            "description": "Which is true, mostly.",
            "critical_success": "They nod, so moved by your honesty that they send you home with a motivational poster and a huge hug.",
            "success": "They accept this, a bit sadly, and ask you to 'come back soon, champ'.",
            "mild_success": "You say you've been busy and they say 'we've all been busy', in a way that's deeply sad.",
            "mild_failure": "You say you've been busy, and Winston bursts into tears at the idea of your busyness.",
            "failure": "They show you a chart of how often you've come to the gym. It's mostly empty. They have drawn little sad faces.",
            "critical_failure": "Your excuse falls apart when a chad says he saw you at the cinema. The room gasps in a sorrowful chord.",
            "checks": {"social": 1},
            "effects": {"stress": "-XS"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["depressed"]},
                    "success": "You start to say you've been busy and it comes out as the truth instead. Winston just nods. 'Come and sit with us, champ. No lifting.'",
                    "mild_success": "They can tell it isn't really busyness. They don't push, and someone slips a flapjack into your bag.",
                    "failure": "They show you a chart of your visits. Then they look at your face, put it away, and don't know what to say.",
                }
            ],
            "critical_failure_effects": {"social": -25},
        },
    ],
}
