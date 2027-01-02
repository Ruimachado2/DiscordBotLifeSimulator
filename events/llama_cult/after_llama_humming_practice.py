# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_humming_practice [llama_cult/humming_practice.py]: drown_it_out on a loss (in 2 to 8 days)
# May book:
#   then_llama_humming_practice [llama_cult/then_llama_humming_practice.py]: challenge_them_to_a_lid_off on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_humming_practice, when "drown_it_out" went badly.

EVENT = {
    "id": "after_llama_humming_practice",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_humming_practice",
        "option": "drown_it_out",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Return of the Hum",
    "description": "You tried to drown out the robes' humming with **a couple of saucepan lids**, and it did not go your way. Tonight a robed delegation is at your door, holding two lids of their own.",
    "options": [
        {
            "label": "Apologise for the racket",
            "description": "Humbly. They like humbly.",
            "critical_success": "Your apology is so small and shy that one of them weeps. They promise to practise in a cellar.",
            "success": "They accept it with a nod and agree to stop at nine.",
            "mild_success": "They accept, and hum a short thank-you that lasts forty minutes.",
            "mild_failure": "They accept, then ask you to apologise again, more quietly.",
            "failure": "Your apology is judged to be showing off, and the hum gets louder.",
            "critical_failure": "They forgive you so thoroughly that they stay the night to prove it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
        },
        {
            "label": "Challenge them to a lid battle",
            "key": "challenge_them_to_a_lid_off",
            "description": "Your lids against theirs. No mercy.",
            "critical_success": "You finish with a long, shining roll of the lids that stops them in the middle of a hum. They bow, and the street claps.",
            "success": "You are louder than them, and they accept defeat politely.",
            "mild_success": "A draw, which you celebrate far more than they do.",
            "mild_failure": "They turn out to have rhythm. You do not.",
            "failure": "Your arms give out in minutes and they play a song to celebrate winning.",
            "critical_failure": "A window cracks on the final crash, and it is yours.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask for the tenor part",
            "description": "If you can't beat them, find your note.",
            "critical_success": "You find a note so pure that the whole circle falls silent to hear it. You walk home glowing.",
            "success": "You hum along and find it surprisingly restful.",
            "mild_success": "You manage one note, and hold it for dear life.",
            "mild_failure": "You are put next to the man who hums flat.",
            "failure": "You are asked, very gently, to mime.",
            "critical_failure": "You cannot stop. You hum through breakfast and two conversations.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
