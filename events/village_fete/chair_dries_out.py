# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_sponge_stocks [village_fete/sponge_stocks.py]: suggest_the_chair_goes_in on a win (in 3 to 8 days)
# May book:
#   fete_first_meeting [village_fete/first_meeting.py]: join_the_committee on a win (in 3 to 8 days)
# --- End of story links ---

# Follows getting the committee chair into the wet sponge stocks.

EVENT = {
    "id": "fete_chair_dries_out",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "fete_sponge_stocks",
        "option": "suggest_the_chair_goes_in",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "once": True,
    "title": "The Chair Remembers",
    "description": "The committee chair is on your step, finally dry. 'Nobody has put me in those stocks in twenty years,' she says. She's holding the committee minutes and a pen.",
    "options": [
        {
            "label": "Join the committee",
            "description": "She's asking. Sort of.",
            "critical_success": "Your first motion, chips at every meeting, passes to a standing ovation.",
            "success": "You're in. The minutes now have your name on them, spelt right.",
            "mild_success": "You're made deputy in charge of folding tables.",
            "mild_failure": "You're put in charge of the portable lavatories.",
            "failure": "You nod at the wrong moment and become treasurer of a fund with nothing in it but a note saying someone owes it money.",
            "critical_failure": "You're chair by teatime. She has gone on holiday and left you the keys.",
            "effects": {"social": "+M"},
            "checks": {"intelligence": 1},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Offer to take your turn in the stocks",
            "description": "Fair is fair.",
            "critical_success": "She misses with every sponge, laughs until she cries and says you're even.",
            "success": "You take your soaking like a grown-up. Now it's fair.",
            "mild_success": "She only throws three, but she aims them well.",
            "mild_failure": "She's been practising.",
            "failure": "The whole committee has brought a bucket each.",
            "critical_failure": "They go for tea and forget you're still locked in.",
            "effects": {"happiness": "+M"},
            "checks": {"happiness": 1},
            "sets": {"flags": ["mood_soggy"]},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Pretend you don't recognise her dry",
            "description": "It's an easy mistake.",
            "critical_success": "She's so pleased to look that different that she gives you a free season's raffle tickets and leaves.",
            "success": "She doubts herself for a moment and wanders off.",
            "mild_success": "She leaves, but writes something in the margin.",
            "mild_failure": "She reminds you, in detail, with actions.",
            "failure": "She reads your suggestion back to you from the minutes.",
            "critical_failure": "She makes a new rule about you in particular, and everyone votes for it.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}
