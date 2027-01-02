# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_director_tantrum [amateur_dramatics/director_tantrum.py]: seize_the_director_s_chair on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows play_director_tantrum, when "seize_the_director_s_chair" went badly.

EVENT = {
    "id": "after_play_director_tantrum_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "play_director_tantrum",
        "option": "seize_the_director_s_chair",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Prompter's Chair",
    "description": "Your time in the director's chair did not go well. The company has kindly offered you a **smaller job: prompter**. You sit behind the curtain with the script and remind people of their lines.",
    "options": [
        {
            "label": "Accept it humbly",
            "description": "Whisper when needed",
            "critical_success": "You save the show a dozen times. At the curtain call they drag you out for the loudest cheer.",
            "success": "Your whispers are perfectly timed. All is forgiven.",
            "mild_success": "You help, though once or twice the audience helps back.",
            "mild_failure": "You lose your place during the long speech.",
            "failure": "You prompt the wrong play.",
            "critical_failure": "You drop the script and reassemble it in an order nobody has seen before.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": 15},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Prompt creatively",
            "description": "Improve the lines as you go",
            "critical_success": "Your new lines get the biggest laughs of the run. The local paper calls it daring.",
            "success": "A few tweaks, all for the better. Nobody notices it was you.",
            "mild_success": "Gerry likes your lines. Gerry is the only one.",
            "mild_failure": "An actor stops dead to ask what on earth you just said.",
            "failure": "Your line about fog sets off a real alarm.",
            "critical_failure": "The cast repeat every word you say, including 'oh, bother, where's my sandwich'.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Make the teas instead",
            "description": "Far from any script",
            "critical_success": "Your interval tea is so good that people book for it. The takings are excellent and you're given a share.",
            "success": "Hot tea, happy cast, no drama.",
            "mild_success": "The tea's fine. There's a brief biscuit dispute.",
            "mild_failure": "You run out of milk before the second act.",
            "failure": "The urn blows the fuses mid-scene.",
            "critical_failure": "You tip the urn over the costumes and have to put it right.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": 15},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
