# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_tip_screen_pressure [money_madness/after_money_tip_screen_pressure.py]: make_the_barista_a_speech_about_service on a loss (in 2 to 8 days)
#   after_money_tip_screen_pressure_well [money_madness/after_money_tip_screen_pressure_well.py]: make_the_barista_a_speech_about_service on a win (in 2 to 8 days)
# --- End of story links ---

# The Tip Screen

EVENT = {
    "id": "money_tip_screen_pressure",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Tip Screen",
    "description": (
        "You buy a coffee. The card machine turns round and asks, in big friendly letters, if you would like to add a tip of twenty, twenty-five or thirty per cent. For a coffee. That someone just handed to you across a counter.\n\nThe coffee maker smiles. The queue behind you all sighs at the same time."
    ),
    "options": [
        {
            "label": "Tap the middle option",
            "description": "Twenty-five per cent. It's easier than thinking.",
            "critical_success": "The barista is so delighted they draw a tiny heart in the foam and give you a free biscotti. The queue applauds, a bit.",
            "success": "The barista beams and your coffee arrives with a smiley face. You feel generous, if a little poorer.",
            "mild_success": "You feel nice for about nine seconds. Then you work out the percentage.",
            "mild_failure": "You mean to tap twenty and tap thirty. It's a very big tip for a very small cup.",
            "failure": "The machine gets stuck and tips you into a total of fourteen pounds. The queue looks away politely.",
            "critical_failure": "You tip on a typo. The machine takes the full amount, and the barista has to give you a refund slip, in front of everyone.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+S"},
        },
        {
            "label": "Select 'No tip' and meet their eyes",
            "description": "Brave. Possibly regrettable.",
            "critical_success": "The barista does not mind at all, and you realise nobody was ever judging you. You leave feeling free.",
            "success": "You tap 'No tip' and say thank you with a smile. Nobody minds, and your coffee is fine.",
            "mild_success": "You feel their eyes on your back all the way to the door, but it is your money, and you keep it.",
            "mild_failure": "Your coffee comes out a little lukewarm. You decide that this is a coincidence and bravely drink it.",
            "failure": "The barista's sigh is tiny but somehow very loud, and the whole queue hears it. You wear a hat for a week to hide.",
            "critical_failure": "The barista writes a name on your cup that isn't yours, and that name is 'Scrooge'. The whole cafe calls it out.",
            "checks": {"social": 1},
            "effects": {"money": "+XS", "stress": "+S"},
        },
        {
            "label": "Pay with cash instead",
            "description": "Machines can't ask you anything if you hold coins.",
            "critical_success": "You find the exact money in your coat, put it down with a clink and walk out like a tiny hero.",
            "success": "You pay in coins and add a little extra. The barista is happy, the machine sulks, and you feel very stylish.",
            "mild_success": "It takes a while to count the coppers, but it works. The queue is mostly sympathetic.",
            "mild_failure": "You are forty pence short and the barista waves you off with a kindly, patient smile that hurts.",
            "failure": "The only cash you have is a very old banknote. The shop does not take old money.",
            "critical_failure": "You drop your entire purse. A coin rolls under the display and a very kind child has to be paid to retrieve it.",
            "checks": {"money": 1},
            "effects": {"money": "-XS", "stress": "+XS"},
        },
        {
            "label": "Make the barista a speech about service",
            "description": "A talk about modern pay, in the queue.",
            "critical_success": "The barista agrees passionately, the queue joins in and the owner gives all staff a rise. You are given a free scone.",
            "success": "Your speech starts a friendly chat about how everything costs too much. Everyone leaves feeling understood.",
            "mild_success": "People nod politely and some even listen. You get your coffee, and it is slightly overfilled.",
            "mild_failure": "Your speech goes on a bit. The barista is polite, the queue is not, and the coffee is cold by the end.",
            "failure": "You forget what you were saying halfway through and finish with 'anyway, thanks'. It is not an exciting ending.",
            "critical_failure": "Someone films your speech and it spreads online in the worst way. You are now the Person Who Spoke About Tips.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "+S"},
            "critical_failure_sets": {"flags": ["mood_humiliated", "mood_viral"]},
        },
    ],
}
