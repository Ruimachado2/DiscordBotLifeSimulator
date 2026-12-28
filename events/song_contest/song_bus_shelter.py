# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_juries [song_contest/song_juries.py]: any option on a win (in 4 to 8 days)
# --- End of story links ---

# Song contest, epilogue after a win: the winners have to put on next
# year's contest.

EVENT = {
    "id": "song_bus_shelter",
    "title": "The Winner Hosts It",
    "description": "You'd forgotten the small print. The winner hosts.\n\nThe council has set aside a budget (a tin), a venue (the bus shelter) and a presenter (you). Eleven delegations have already arrived, a year early, to get a good seat.",
    "followup_only": True,
    "faction": "council",
    "after": {
        "event": "song_juries",
        "outcome": "win",
        "in_days": [
            4,
            8,
        ],
    },
    "options": [
        {
            "label": "Make the bus shelter magnificent",
            "description": "Bunting covers most things.",
            "critical_success": "It's declared the finest small venue on the coast. Buses stop there out of respect.",
            "success": "People come from miles around to see it lit up. Somebody proposes in it.",
            "mild_success": "It's snug, but the acoustics are oddly good and nobody's coat blows off.",
            "mild_failure": "It looks like a bus shelter with bunting on. A bus stops. Two acts get on it.",
            "failure": "The bus shelter has a leak, a queue and now eleven sulking delegations.",
            "critical_failure": "The bunting catches the number 9 bus, and the number 9 bus takes the shelter to Puddlecombe. The contest goes with it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Charge the delegations rent",
            "description": "They're in your garden, after all.",
            "conduct": "selfish",
            "critical_success": "They pay a year in advance and leave after a week. The lawn even comes back.",
            "success": "Eleven tents at a fair rate. You've never been so popular or so solvent.",
            "mild_success": "You collect enough to cover the lawn, which will need it.",
            "mild_failure": "You charge one of them. It's the only one that was leaving.",
            "failure": "They call it hospitality and thank you for it. You haven't the words in eleven languages.",
            "critical_failure": "They pay you in promises, and one in moss. Then they want the garden kept down.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Hand it on to Flumpania",
            "description": "They came second. They have a hall.",
            "critical_success": "They name the hall after you, spell it nearly right and pay for everything.",
            "success": "They're honoured. You're given a seat in the front row and no jobs at all.",
            "mild_success": "They agree to take it, and only send three invoices for the privilege.",
            "mild_failure": "They'll do it if you bring the bus shelter.",
            "failure": "They decline by return of stamp. You're still hosting.",
            "critical_failure": "They accept, on the condition that you fill in the acceptance for them. It's forty pages, in Flumpanian.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "mild_success": "-XS",
            },
        },
        {
            "label": "Present it yourself",
            "description": "They're all here. Why wait a year? In something that catches the light, obviously.",
            "critical_success": "By the end of the night you've ended two old feuds and started a craze for whatever it is you're wearing.",
            "success": "You're warm, quick and only slightly sequinned. They ask you back.",
            "mild_success": "You get everybody's name nearly right and keep it under four hours.",
            "mild_failure": "You read the cue cards in the wrong order. It has a certain honesty.",
            "failure": "Your joke about Muddle Junction is met with an official silence. It lasts nine minutes.",
            "critical_failure": "You announce the winner before anybody has sung. You were reading out the raffle.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
        },
    ],
}
