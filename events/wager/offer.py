# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_wager_offer [wager/after_wager_offer.py]: tell_him_to_mind_his_own_business on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The wager: {neighbour} bets the character can't keep a promise. The stake,
# the days and how it's lost are engine/wager.py's.

EVENT = {
    "id": "wager_offer",
    "title": "Mr Pemberton Bets You Can't",
    "description": "{neighbour} leans over the hedge with a small black notebook and a look you don't care for. He's been keeping a record of your decisions. He's drawn a graph.\n\n'I'll put ten a day on it,' he says. 'Ten days. You won't last. I've seen you.' He licks his pencil. 'What'll you give up?'\n\nPick one of these on any poll and it's lost: the poll will tell you which they are.",
    "once": True,
    "weight": 14,
    "conditions": {"cast": {"neighbour": "met"}},
    "options": [
        {
            "label": "Give up spending",
            "description": "Ten days without picking anything that costs money.",
            "critical_success": "You shake on it so firmly that a coin falls out of HIS pocket.",
            "success": "You shake on it. He writes the date and underlines it.",
            "mild_success": "You shake on it. He wipes his hand afterwards, but he does shake.",
            "mild_failure": "You shake on it, and he asks you to lend him the pencil money. It's started already.",
            "failure": "You shake on it with your wallet in your hand. He makes a note.",
            "critical_failure": "You shake on it and buy a drink to celebrate. He lets you off that one, as a loan of hope.",
            "key": "spend",
            "effects": {"happiness": "+S"},
            "choice_sets": {"flags": ["wager_spend", "wager_on"]},
        },
        {
            "label": "Give up the hard way",
            "description": "Ten days without picking anything marked hard.",
            "critical_success": "'Easy,' you say, and it's the best thing you could have said. His pencil snaps.",
            "success": "You shake on it, and find a comfortable chair to do it from.",
            "mild_success": "You shake on it. He says he's seen you climb things for no reason.",
            "mild_failure": "You shake on it, and already there's a fence you'd quite like to jump.",
            "failure": "You shake on it, hard. He asks if that counts. You both look it up.",
            "critical_failure": "You shake on it, and vault the hedge to do it. He lets it go, but he draws it.",
            "key": "hard",
            "effects": {"happiness": "+S"},
            "choice_sets": {"flags": ["wager_hard", "wager_on"]},
        },
        {
            "label": "Give up the easy way",
            "description": "Ten days without picking anything marked easy.",
            "critical_success": "You shake on it, turn round and go home by the roof. He sits down.",
            "success": "You shake on it with the wrong hand, to show him.",
            "mild_success": "You shake on it. It's going to be a long ten days.",
            "mild_failure": "You shake on it, and lean on the gate. He looks at the gate. You stop leaning.",
            "failure": "You shake on it and he opens the gate for you. It's a trap. You climb.",
            "critical_failure": "You shake on it, sit down, get up again and don't know what to do with yourself.",
            "key": "easy",
            "effects": {"happiness": "+S"},
            "choice_sets": {"flags": ["wager_easy", "wager_on"]},
        },
        {
            "label": "Tell him to mind his own business",
            "description": "He won't. It's his life's work.",
            "critical_success": "'I shall have to start again,' he says, and tears up the graph. You've never seen him so happy.",
            "success": "He shuts the notebook. 'Shame,' he says. 'I'd bought a tin for the money.'",
            "mild_success": "He says he'll put you down as 'nervous'.",
            "mild_failure": "He says it IS his business, and shows you the business card.",
            "failure": "He turns to a fresh page and writes your name at the top, in capitals.",
            "critical_failure": "He agrees to stop. He's in your garden, agreeing to stop, until dark.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "choice_sets": {"flags": ["wager_declined"]},
        },
    ],
}
