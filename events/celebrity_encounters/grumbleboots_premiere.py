# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_puppet_star_needs_agent [celebrity_encounters/puppet_star_needs_agent.py]: any option except walk_away_very_quickly on a win (in 7 to 15 days)
# --- End of story links ---

# Follows helping Mr Grumbleboots back into work: the comeback premieres.

EVENT = {
    "id": "celeb_grumbleboots_premiere",
    "title": "The Grumbleboots Comeback",
    "description": "An envelope made of felt arrives. It's an invitation to the first night of Mr Grumbleboots' new comeback show, 'Back in the Sett'. He has saved you a seat in the front row and written underneath, in tiny capital letters: DON'T MAKE ANYTHING OF IT.",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "after": [
        {
            "event": "celeb_puppet_star_needs_agent",
            "option": "become_his_puppeteer",
            "outcome": "win",
            "in_days": [7, 15],
        },
        {
            "event": "celeb_puppet_star_needs_agent",
            "option": "negotiate_him_a_comeback",
            "outcome": "win",
            "in_days": [7, 15],
        },
        {
            "event": "celeb_puppet_star_needs_agent",
            "option": "take_him_to_a_nice_caf",
            "outcome": "win",
            "in_days": [7, 15],
        },
    ],
    "options": [
        {
            "label": "Sit in the front row and cry",
            "description": "You did watch him every morning.",
            "critical_success": "He grumpily thanks you by name from the stage, and then has to stop because he gets too emotional. It's the best night you can remember.",
            "success": "You cry at the theme tune. He pretends to be disgusted and passes you a tiny hanky.",
            "mild_success": "You manage a small, dignified sniff.",
            "mild_failure": "You cry so loudly that he stops the show to tell you to stop it.",
            "failure": "You fall asleep before the second sketch. He noticed. He noticed immediately.",
            "critical_failure": "You cry loudly all through his big solo song and he bites you on the way out, just to make a point.",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
        {
            "label": "Ask about your share",
            "key": "ask_about_your_percentage",
            "description": "Business is business.",
            "critical_success": "He grumbles, then hands over a felt envelope stuffed with far more than you agreed. 'Don't,' he says, when you try to thank him.",
            "success": "He pays up, in full, out of a teacup.",
            "mild_success": "He pays most of it and takes off the cost of a café bill from when you were a child.",
            "mild_failure": "His new agent, a ruthless otter puppet, says there's been a restructuring.",
            "failure": "He says percentages are for people with faith in him, and yours wavered.",
            "critical_failure": "The otter takes you to court instead.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Shout at him, for fun",
            "key": "heckle_him_affectionately",
            "description": "He'd be worried if you didn't.",
            "critical_success": "Your shout and his answer are so good they're written into the next series, with your name on it and a fee.",
            "success": "He fires one back and the house roars. He's never looked happier.",
            "mild_success": "He mutters 'amateur' and carries on.",
            "mild_failure": "Your heckle lands in a silence, during the sad bit.",
            "failure": "A front row of grown-ups who watched him as children turns on you.",
            "critical_failure": "He walks off the stage angry and the show is over. The newspapers say it's your fault.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "checks": {"social": 1},
        },
        {
            "label": "Watch it at home",
            "description": "He said not to make anything of it.",
            "critical_success": "The show is wonderful, and in the closing credits it says 'For the human. Not bad.' You rewind it nine times.",
            "success": "A cosy night in with your old friend on the TV.",
            "mild_success": "The signal drops for the middle bit, but what you saw was good.",
            "mild_failure": "He rings during the adverts to ask where you are.",
            "failure": "He turns up afterwards with a stool and re-performs the whole thing in your lounge until four.",
            "critical_failure": "He follows the empty seat home, sits on your bed and judges you until morning.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
