"""
Faction memberships: the rare stories that can end with the character
belonging to a faction (engine/memberships.py books their first card).

A life gets at most one of these stories, so at most one membership.
"""

from ..types import Membership

# Nobody is invited to anything before this age.
AGE_TO_BE_INVITED = 18

# Set by every story's first card: no second story in the same life.
STORY_STARTED = "had_faction_story"

MEMBERSHIPS: dict[str, Membership] = {
    "council": {
        "flag": "member_council",
        "folder": "council_mole",
        "first_card": "mole_the_vacancy",
        # Trusted enough to be let through the staff door.
        "conditions": {"rep": {"council": {"min": 3}}},
        "chance_per_day": 0.00075,
    },
    "neighbours": {
        "flag": "member_neighbours",
        "folder": "hedge_war",
        "first_card": "battle_first_blood",
        # A war needs a street that already can't stand you.
        "conditions": {"rep": {"neighbours": {"max": -4}}},
        "chance_per_day": 0.07,
    },
    "vampires": {
        "flag": "member_vampires",
        "folder": "vampire_household",
        "first_card": "household_the_invitation",
        "conditions": {"rep": {"vampires": {"min": 1}}},
        "chance_per_day": 0.0055,
    },
    "frogs": {
        "flag": "member_frogs",
        "folder": "pond_party",
        "first_card": "pond_the_summons",
        "conditions": {"rep": {"frogs": {"min": 1}}},
        "chance_per_day": 0.0018,
    },
    "cult": {
        "flag": "member_cult",
        "folder": "humble_ascent",
        "first_card": "ascent_the_blank_invitation",
        # Already one of the followers, and one the flock is fond of.
        "conditions": {"flags": ["llama_follower"], "rep": {"cult": {"min": 2}}},
        "chance_per_day": 0.01,
        # Stop being a follower (there are many ways) and the membership goes too.
        "needs_flag": "llama_follower",
    },
}
