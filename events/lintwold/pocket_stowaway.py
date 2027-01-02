# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   lintwold_way_out [lintwold/way_out.py]: any option except stay_in_lintwold_a_little_longer on a win (in 3 to 9 days)
# --- End of story links ---

# Follows getting out of Lintwold (lintwold_way_out): something came back in your pocket.

EVENT = {
    "id": "lintwold_stowaway",
    "title": "Something in Your Pocket",
    "description": "You're doing the washing, the first normal thing in ages, when your pocket sneezes. A very small moth in a cardigan climbs out, brushes itself down and looks round your kitchen. It has followed you all the way from Lintwold, where no time passed, to here, where it does.",
    "once": True,
    "conditions": {"flags": ["escaped_lintwold"]},
    "after": [
        {
            "event": "lintwold_way_out",
            "option": "push_through_the_coats",
            "outcome": "win",
            "in_days": [3, 9],
        },
        {
            "event": "lintwold_way_out",
            "option": "follow_the_moth_duchess_s_map",
            "outcome": "win",
            "in_days": [3, 9],
        },
        {
            "event": "lintwold_way_out",
            "option": "shout_until_someone_hears",
            "outcome": "win",
            "in_days": [3, 9],
        },
        {
            "event": "lintwold_way_out",
            "option": "ride_home_on_the_sock_flock",
            "outcome": "win",
            "in_days": [3, 9],
        },
    ],
    "options": [
        {
            "label": "Give it the airing cupboard",
            "description": "Warm, dark and full of things it can't eat. In theory.",
            "critical_success": "It repairs every hole in every jumper you own, with stitches too small to see, and refuses to be paid.",
            "success": "It settles in happily and leaves you tiny, perfect buttons as rent.",
            "mild_success": "It eats one scarf and apologises very sincerely.",
            "mild_failure": "It invites the cousins. The cousins are full size.",
            "failure": "Your winter coat now has holes big enough to look through.",
            "critical_failure": "The airing cupboard starts to smell of Lintwold and goes a lot further back than it used to.",
            "effects": {"happiness": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Take it back to the wardrobe",
            "description": "It'll want its own sky.",
            "critical_success": "The door opens a crack. The moth bows, and someone on the other side hands you a warm lint pie and every odd sock you ever lost.",
            "success": "It waves a feeler, hops through and is gone. Your wardrobe smells nice for a week.",
            "mild_success": "It goes in, then comes out again for its cardigan.",
            "mild_failure": "The wardrobe is just a wardrobe today. The moth gives you an unhappy look.",
            "failure": "You open the door too far and lose half your coats to the other side.",
            "critical_failure": "You lean in too far and spend an hour in the dark, hearing your own kitchen clock.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put it on a wool wash",
            "description": "You were doing one anyway.",
            "critical_success": "It has the time of its life, comes out fluffy and twice as happy, and irons the rest of the basket.",
            "success": "It enjoys the rinse, objects to the spin and dries off on the radiator.",
            "mild_success": "It shrinks a bit. It takes it well.",
            "mild_failure": "It clings to the glass and stares at you for the full cycle.",
            "failure": "It floods the kitchen getting out.",
            "critical_failure": "The machine eats the moth's cardigan. There are consequences. All of them are about your jumpers.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
